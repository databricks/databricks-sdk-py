"""Server-Sent Events (SSE) support shared by SDK mixins that consume HTTP event streams.

Nothing here knows about a specific API: callers supply the event conversion and the
terminal-event rule, so several streaming endpoints can share one decoder and one
stream lifecycle.
"""

import codecs
import io
import json
import re
import unicodedata
from dataclasses import dataclass
from http.client import HTTPException
from typing import Any, Callable, Generic, Iterator, List, Optional, TypeVar
from urllib.parse import quote

import requests
from urllib3.exceptions import HTTPError
from urllib3.util.retry import Retry

from databricks.sdk.core import ApiClient
from databricks.sdk.errors import DatabricksError

T = TypeVar("T")

# The default SDK read timeout (60s) is a per-read limit, which an agent that
# thinks for a while between two events would exceed.
DEFAULT_STREAM_READ_TIMEOUT_SECONDS = 600.0

# Bounds what a server that never ends a line or a frame can make the client buffer.
# A terminal event repeats every output item of the response, so legitimate frames
# reach megabytes.
DEFAULT_MAX_FRAME_SIZE = 32 * 1024 * 1024

# Upper bound of one read from the connection; data is yielded as soon as it arrives.
_READ_SIZE = 64 * 1024

_LINE_END = re.compile(r"\r\n|\r|\n")
_RETRY_VALUE = re.compile(r"[0-9]{1,9}")


@dataclass
class ServerSentEvent:
    """One decoded SSE frame."""

    data: str
    event: Optional[str] = None
    id: Optional[str] = None
    retry: Optional[int] = None

    def json(self) -> Any:
        return json.loads(self.data)


class StreamInterruptedError(Exception):
    """The stream ended, or the connection failed, before a terminal event arrived.

    The server may still be executing the request; closing or losing the stream does
    not cancel it.
    """


class SSEFrameTooLargeError(Exception):
    """A frame exceeded the decoder's size limit."""


class SSEDecoder:
    """Incrementally decodes a byte stream into SSE frames.

    Tolerates chunk boundaries anywhere, including inside a multi-byte character or
    between the CR and LF of a line ending. Each received character is scanned once,
    however small the chunks are.

    :param max_frame_size: the most characters one frame may hold before
        :class:`SSEFrameTooLargeError` is raised.
    """

    def __init__(self, max_frame_size: int = DEFAULT_MAX_FRAME_SIZE) -> None:
        self._utf8 = codecs.getincrementaldecoder("utf-8")(errors="replace")
        self._max_frame_size = max_frame_size
        # The line that has not ended yet. Appending to a buffer keeps a long line that
        # arrives in small chunks from being rescanned or recopied on every chunk, and
        # from being held as one object per chunk.
        self._line = io.StringIO()
        self._line_size = 0
        self._after_cr = False
        self._at_start = True
        self._reset_frame()

    def _reset_frame(self) -> None:
        self._data: List[str] = []
        self._data_size = 0
        self._event: Optional[str] = None
        self._id: Optional[str] = None
        self._retry: Optional[int] = None

    def feed(self, chunk: bytes) -> List[ServerSentEvent]:
        """Adds received bytes and returns the frames they complete."""
        return self._consume(self._utf8.decode(chunk))

    def flush(self) -> List[ServerSentEvent]:
        """Signals end of input. A frame not closed by a blank line is discarded, per the SSE spec."""
        events = self._consume(self._utf8.decode(b"", final=True))
        self._take_line()
        self._reset_frame()
        return events

    def _consume(self, text: str) -> List[ServerSentEvent]:
        if not text:
            return []
        if self._at_start:
            text = text.lstrip("﻿")
            self._at_start = False
        start = 0
        if self._after_cr:
            # The previous chunk ended with a CR that already ended its line; an LF
            # here is the second half of that CRLF.
            self._after_cr = False
            if text.startswith("\n"):
                start = 1
        events: List[ServerSentEvent] = []
        for line_end in _LINE_END.finditer(text, start):
            self._append_to_line(text[start : line_end.start()])
            start = line_end.end()
            event = self._on_line(self._take_line())
            if event is not None:
                events.append(event)
        self._after_cr = text.endswith("\r")
        self._append_to_line(text[start:])
        return events

    def _append_to_line(self, piece: str) -> None:
        if not piece:
            return
        self._line.write(piece)
        self._line_size += len(piece)
        if self._line_size + self._data_size > self._max_frame_size:
            raise SSEFrameTooLargeError(f"SSE frame exceeds {self._max_frame_size} characters")

    def _take_line(self) -> str:
        line = self._line.getvalue()
        self._line = io.StringIO()
        self._line_size = 0
        return line

    def _on_line(self, line: str) -> Optional[ServerSentEvent]:
        if line == "":
            return self._dispatch()
        if line.startswith(":"):
            return None  # comment, commonly used as a keep-alive
        name, _, value = line.partition(":")
        if value.startswith(" "):
            value = value[1:]
        if name == "data":
            self._data.append(value)
            self._data_size += len(value) + 1
        elif name == "event":
            self._event = value
        elif name == "id":
            if "\0" not in value:
                self._id = value
        elif name == "retry":
            # isdigit() also accepts non-ASCII digits and has no length limit, and both make int() fail or stall.
            if _RETRY_VALUE.fullmatch(value):
                self._retry = int(value)
        return None

    def _dispatch(self) -> Optional[ServerSentEvent]:
        if not self._data:
            self._reset_frame()
            return None
        event = ServerSentEvent(data="\n".join(self._data), event=self._event, id=self._id, retry=self._retry)
        self._reset_frame()
        return event


def path_segment(value: str) -> str:
    """Encodes an ID as exactly one URL path segment, so that it cannot address another route.

    Path separators and dot segments are refused instead of encoded. ``.`` and ``..``
    are unreserved characters, so HTTP clients decode them again and then remove the
    segment; and a server or proxy that decodes ``%2F`` before it normalizes the path
    would turn an encoded separator back into a real one. A percent sign is refused for
    the same reason: an ID that is already percent-encoded would survive one decode.
    The checks apply to the NFKC form, because compatibility characters such as the
    fullwidth ``／`` become these characters wherever the path is normalized.

    :raises ValueError: when the value, once NFKC-normalized, is empty or ``.``, or
        contains ``/``, ``\\``, ``..`` or ``%``.
    """
    normalized = unicodedata.normalize("NFKC", value)
    if normalized in ("", ".") or any(unsafe in normalized for unsafe in ("/", "\\", "..", "%")):
        raise ValueError(f"invalid ID {value!r}: it cannot be used as a URL path segment")
    return quote(value, safe="")


def workspace_headers(api: ApiClient) -> dict:
    """The header that selects the configured workspace on hosts that serve several, as generated methods send."""
    workspace_id = api._cfg.workspace_id
    return {"X-Databricks-Workspace-Id": workspace_id} if workspace_id else {}


def open_event_stream(
    api: ApiClient,
    method: str,
    path: str,
    *,
    body: Optional[dict] = None,
    query: Optional[dict] = None,
    read_timeout_seconds: Optional[float] = None,
) -> requests.Response:
    """Sends an authenticated request and returns the still-open streaming response.

    The request is sent at most once, because replaying a request that starts
    server-side work would start it twice. That is why this bypasses ``ApiClient.do``,
    which retries connection errors and timeouts whatever the HTTP method, why it
    refuses a caller-supplied ``Config.http_adapter`` that would replay the request, or
    whose retry behavior cannot be inspected, and why redirects are reported instead of
    followed.

    :raises ValueError: when the configured HTTP adapter retries ``method``, or is not exactly
        ``requests.adapters.HTTPAdapter``.
    :raises DatabricksError: when the server answers with a redirect.
    """
    base = api._api_client
    url = f"{api._cfg.host}{path}"
    adapter = _mounted_adapter(base._session, url)
    if adapter is not None:
        _reject_replaying_adapter(adapter, method)
    headers = {
        **api._cfg._custom_headers,
        **workspace_headers(api),
        "Accept": "text/event-stream",
        "Cache-Control": "no-store",
        "User-Agent": base._user_agent_base,
    }
    response = base._perform(
        method,
        url,
        query=query,
        headers=headers,
        body=body,
        raw=True,
        timeout=(base._http_timeout_seconds, read_timeout_seconds or DEFAULT_STREAM_READ_TIMEOUT_SECONDS),
        allow_redirects=False,
    )
    if 300 <= response.status_code < 400:
        location = response.headers.get("Location", "<no Location header>")
        response.close()
        raise DatabricksError(
            f"the streaming request was redirected with HTTP {response.status_code} to {location}; "
            "redirects are not followed, because that would send the request twice"
        )
    return response


def _mounted_adapter(session: requests.Session, url: str) -> Optional[Any]:
    """The transport adapter configured for ``url``, or None when the session has none.

    Reads the mounts instead of calling ``Session.get_adapter``, which HTTP mocking
    libraries replace in tests; a mock is not the configured transport.
    """
    for prefix, adapter in session.adapters.items():
        if url.lower().startswith(prefix.lower()):
            return adapter
    return None


def _reject_replaying_adapter(adapter: Any, method: str) -> None:
    """Raises unless ``adapter`` is known to send a ``method`` request at most once.

    Retries of a failed connection attempt are fine: the request was never sent. The
    adapter may be shared with concurrent requests, so its settings are left untouched.
    """
    # Only the stock HTTPAdapter is known to send once per attempt and to keep its whole retry
    # policy in max_retries; another transport, or a subclass that overrides send(), might replay.
    if type(adapter) is not requests.adapters.HTTPAdapter:
        raise ValueError(
            f"Config.http_adapter is a {type(adapter).__name__}, not the stock requests HTTPAdapter, so it cannot be "
            f"checked for retrying {method.upper()} requests, which could start the same response twice."
        )
    retry = getattr(adapter, "max_retries", None)
    if not isinstance(retry, Retry):
        raise ValueError(
            f"Config.http_adapter has a {type(retry).__name__} max_retries, whose retry policy cannot be "
            f"checked for retrying {method.upper()} requests, which could start the same response twice."
        )
    if retry.total is not None and not retry.total > 0:
        return

    def allows(budget: Any) -> bool:
        # None defers to ``total``; False and 0 both disable that kind of retry.
        return budget is None or budget > 0

    # allowed_methods gates only urllib3's read and status retries; its "other" branch
    # (for example an SSLError after the request was sent) retries whatever the method.
    method_retryable = not retry.allowed_methods or method.upper() in retry.allowed_methods
    read_replays = method_retryable and allows(retry.read)
    # A 413, 429 or 503 response carrying Retry-After is retried whatever status_forcelist says.
    status_replays = (
        method_retryable
        and allows(retry.status)
        and bool(retry.status_forcelist or getattr(retry, "respect_retry_after_header", True))
    )

    if read_replays or allows(retry.other) or status_replays:
        raise ValueError(
            f"Config.http_adapter retries {method.upper()} requests, which could start the same response twice. "
            f"Use an adapter whose max_retries does not retry {method.upper()} to call a streaming API."
        )


def _iter_bytes(response: requests.Response) -> Iterator[bytes]:
    """Yields the body as it arrives, in pieces of at most ``_READ_SIZE`` bytes."""
    raw = response.raw
    if getattr(raw, "chunked", False):
        # Yields each transfer chunk as it arrives, split when larger than the read size.
        yield from response.iter_content(chunk_size=_READ_SIZE)
    elif hasattr(raw, "read1"):
        # A sized read would block until that many bytes exist, delaying small frames;
        # read1 returns what one read from the socket delivers.
        while True:
            data = raw.read1(_READ_SIZE, decode_content=True)
            if not data:
                return
            yield data
    elif hasattr(getattr(raw, "_fp", None), "read1") and not response.headers.get("Content-Encoding"):
        # urllib3 1.x has no read1 of its own, but the http.client response under it does.
        # Reading there skips urllib3's content decoding, hence only for an unencoded body.
        while True:
            data = raw._fp.read1(_READ_SIZE)
            if not data:
                return
            yield data
    else:
        # Byte-at-a-time reads are the only way left to not block.
        yield from response.iter_content(chunk_size=1)


class EventStream(Generic[T]):
    """Iterates the events of an open SSE response and owns its connection.

    Iteration stops after the first event for which ``is_terminal`` is true. Use as a
    context manager, or call :meth:`close`, to release the connection on early exit.
    Closing the stream does not cancel the server-side work.

    :param convert: maps a decoded frame to the yielded event; return None to skip a
        frame (for example a control frame such as ``[DONE]``).
    :param is_terminal: returns True for the event that ends the stream.

    Transport errors and oversized frames raise :class:`StreamInterruptedError`, with the original as its cause.
    """

    def __init__(
        self,
        response: requests.Response,
        convert: Callable[[ServerSentEvent], Optional[T]],
        is_terminal: Callable[[T], bool],
    ):
        self._response = response
        self._convert = convert
        self._is_terminal = is_terminal
        self._iterator = self._iterate()
        self._closed = False

    def _interrupted(self, reason: str) -> Exception:
        return StreamInterruptedError(reason)

    def _iterate(self) -> Iterator[T]:
        decoder = SSEDecoder()
        try:
            try:
                for chunk in _iter_bytes(self._response):
                    for frame in decoder.feed(chunk):
                        event = self._convert(frame)
                        if event is None:
                            continue
                        if self._is_terminal(event):
                            # Released first: a caller that stops at the terminal event never resumes this generator.
                            self.close()
                            yield event
                            return
                        yield event
            # read1 reports urllib3 errors that requests' own iteration would have wrapped.
            except (requests.RequestException, HTTPError) as e:
                raise self._interrupted(f"connection failed mid-stream: {e}") from e
            except (OSError, HTTPException) as e:  # the urllib3 1.x fallback reads http.client directly
                raise self._interrupted(f"connection failed mid-stream: {e}") from e
            except SSEFrameTooLargeError as e:
                raise self._interrupted(str(e)) from e
            raise self._interrupted("stream ended before a terminal event")
        finally:
            self.close()

    def __iter__(self) -> Iterator[T]:
        return self._iterator

    def __next__(self) -> T:
        return next(self._iterator)

    def close(self) -> None:
        if not self._closed:
            self._closed = True
            self._response.close()

    def __enter__(self) -> "EventStream[T]":
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()
