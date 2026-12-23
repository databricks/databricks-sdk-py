import io
import socket
import threading
import time
from http.client import HTTPException, IncompleteRead
from types import SimpleNamespace

import pytest
import requests
from requests.adapters import BaseAdapter, HTTPAdapter
from urllib3.util.retry import Retry

from databricks.sdk import WorkspaceClient
from databricks.sdk._sse import (
    EventStream,
    ServerSentEvent,
    SSEDecoder,
    SSEFrameTooLargeError,
    StreamInterruptedError,
    _iter_bytes,
    _reject_replaying_adapter,
    open_event_stream,
    path_segment,
)
from databricks.sdk.errors import DatabricksError

from .fixture_server import http_fixture_server
from .sse_server import SseServer, sse_frame


def _decode(raw: bytes, chunk_size: int, **decoder_args) -> list:
    decoder = SSEDecoder(**decoder_args)
    events = []
    for start in range(0, len(raw), chunk_size):
        events += decoder.feed(raw[start : start + chunk_size])
    return events + decoder.flush()


@pytest.mark.parametrize("chunk_size", [1, 2, 3, 7, 1000])
def test_sse_decoder_reassembles_frames_across_chunk_boundaries(chunk_size):
    raw = (
        b"\xef\xbb\xbf: keep-alive comment\r\n"
        b"event: greeting\r\n"
        b"id: 7\r\n"
        b"retry: 1500\r\n"
        b"data: caf\xc3\xa9 \xe2\x98\x95\r\n"
        b"\r\n"
        b"data: line one\n"
        b"data:line two\n"
        b"\n"
        b"event: ignored-because-no-data\n"
        b"\n"
        b"retry: not-a-number\r"
        b"data: cr-only\r"
        b"\r"
        b"data: never dispatched"
    )

    assert _decode(raw, chunk_size) == [
        ServerSentEvent(data="café ☕", event="greeting", id="7", retry=1500),
        ServerSentEvent(data="line one\nline two", event=None, id=None, retry=None),
        ServerSentEvent(data="cr-only", event=None, id=None, retry=None),
    ]


def test_sse_decoder_scans_a_long_line_fed_in_small_chunks_once():
    # Rescanning the unfinished line on every chunk would take hours at this size.
    payload = "x" * 4_000_000
    started = time.monotonic()

    events = _decode(f"data: {payload}\n\n".encode(), chunk_size=3)

    assert events == [ServerSentEvent(data=payload)]
    assert time.monotonic() - started < 60


@pytest.mark.parametrize(
    "value, retry",
    [("1500", 1500), ("0", 0), ("999999999", 999999999), ("1234567890", None), ("²", None), ("1.5", None), ("", None)],
)
def test_sse_decoder_accepts_only_a_short_ascii_decimal_as_retry(value, retry):
    raw = f"retry: {value}\ndata: x\n\n".encode()

    assert _decode(raw, 1000) == [ServerSentEvent(data="x", retry=retry)]


@pytest.mark.parametrize(
    "raw",
    [
        pytest.param(b"data: " + b"x" * 200, id="line that never ends"),
        pytest.param(b"data: 0123456789\n" * 20, id="frame that never ends"),
    ],
)
@pytest.mark.parametrize("chunk_size", [1, 7, 1000])
def test_sse_decoder_refuses_a_frame_over_the_size_limit(raw, chunk_size):
    with pytest.raises(SSEFrameTooLargeError, match="exceeds 100 characters"):
        _decode(raw, chunk_size, max_frame_size=100)


def test_sse_decoder_size_limit_applies_per_frame():
    raw = b"data: 0123456789\n\n" * 20

    assert _decode(raw, 7, max_frame_size=100) == [ServerSentEvent(data="0123456789")] * 20


@pytest.mark.parametrize(
    "max_retries",
    [
        pytest.param(0, id="no retries"),
        pytest.param(Retry(total=0, allowed_methods=None), id="no budget"),
        pytest.param(Retry(total=3, other=False, allowed_methods=["GET"]), id="POST not allowed, no other retries"),
        pytest.param(
            Retry(connect=3, read=False, other=False, status=False, allowed_methods=None),
            id="connection attempts only",
        ),
        pytest.param(
            Retry(connect=3, read=False, other=False, respect_retry_after_header=False, allowed_methods=None),
            id="no status retries configured",
        ),
    ],
)
def test_adapter_that_sends_a_post_once_is_accepted(max_retries):
    _reject_replaying_adapter(HTTPAdapter(max_retries=max_retries), "POST")


@pytest.mark.parametrize(
    "max_retries",
    [
        pytest.param(3, id="other errors ignore the method list"),
        pytest.param(Retry(total=3, allowed_methods=None), id="every method"),
        pytest.param(Retry(total=3, allowed_methods=["GET"]), id="POST not allowed, other errors retried"),
        pytest.param(Retry(total=3, allowed_methods=["POST"]), id="POST allowed"),
        pytest.param(Retry(total=3, allowed_methods=frozenset()), id="empty method set means every method"),
        pytest.param(
            Retry(total=3, read=False, other=False, status=2, allowed_methods=None),
            id="Retry-After responses",
        ),
        pytest.param(Retry(total=None, read=2, other=False, allowed_methods=None), id="read errors"),
        pytest.param(
            Retry(total=None, read=False, other=False, status=2, status_forcelist=[503], allowed_methods=None),
            id="status codes",
        ),
    ],
)
def test_adapter_that_replays_a_post_is_refused(max_retries):
    with pytest.raises(ValueError, match="retries POST requests"):
        _reject_replaying_adapter(HTTPAdapter(max_retries=max_retries), "post")


def test_adapter_with_a_replaced_non_retry_max_retries_is_refused():
    adapter = HTTPAdapter()
    adapter.max_retries = 3

    with pytest.raises(ValueError, match="cannot be checked"):
        _reject_replaying_adapter(adapter, "POST")


def test_adapter_whose_retries_cannot_be_inspected_is_refused():
    class CustomTransport(BaseAdapter):
        def send(self, request, **kwargs):
            raise NotImplementedError

        def close(self):
            pass

    with pytest.raises(ValueError, match="is a CustomTransport, not the stock requests HTTPAdapter"):
        _reject_replaying_adapter(CustomTransport(), "POST")


def test_adapter_subclass_is_refused_because_it_may_resend_on_its_own():
    class RetryingAdapter(HTTPAdapter):
        pass

    with pytest.raises(ValueError, match="is a RetryingAdapter, not the stock requests HTTPAdapter"):
        _reject_replaying_adapter(RetryingAdapter(max_retries=0), "POST")


@pytest.mark.parametrize(
    "value, segment",
    [
        ("01f0agent", "01f0agent"),
        ("a b?c#d", "a%20b%3Fc%23d"),
        ("a.b", "a.b"),
        ("café", "caf%C3%A9"),
    ],
)
def test_path_segment_encodes_an_id_as_one_segment(value, segment):
    assert path_segment(value) == segment


@pytest.mark.parametrize(
    "value",
    [
        "",
        ".",
        "..",
        "...",
        "a/b",
        "a/../b",
        "a\\b",
        "/",
        "%2f",
        "%2e%2e",
        "%2e%2e%2f",
        "100%",
        "．",
        "．．／",
        "a／b",
        "％２ｅ％２ｅ％２ｆ",
    ],
)
def test_path_segment_refuses_ids_that_could_address_another_route(value):
    with pytest.raises(ValueError, match="cannot be used as a URL path segment"):
        path_segment(value)


# ---------------------------------------------------------------------------
# open_event_stream and EventStream, against a local server
# ---------------------------------------------------------------------------

STREAM_PATH = "/api/2.0/test/stream"


def _open_json_stream(host: str, **client_args) -> EventStream:
    """A stream of JSON events that ends at the event carrying ``done`` and skips ``[DONE]`` frames."""
    api = WorkspaceClient(host=host, token="test-token", **client_args).api_client
    response = open_event_stream(api, "POST", STREAM_PATH, body={"question": "q"})
    return EventStream(
        response,
        convert=lambda frame: None if frame.data == "[DONE]" else frame.json(),
        is_terminal=lambda event: event.get("done", False),
    )


@pytest.mark.parametrize("chunked", [True, False], ids=["chunked", "not chunked"])
def test_event_stream_yields_events_as_they_arrive_until_the_terminal_event(chunked):
    release = threading.Event()
    frames = [
        sse_frame("progress", {"n": 1}),
        sse_frame(None, "[DONE]"),
        sse_frame("finished", {"n": 2, "done": True}),
        sse_frame("progress", {"n": 3}),
    ]
    server = SseServer(frames, pause_after_first=release, chunk_size=3, chunked=chunked)
    with http_fixture_server(server) as host:
        with _open_json_stream(host, workspace_id="1234") as stream:
            first = next(stream)
            # The server is still holding back every later frame.
            held_back = not release.is_set()
            release.set()
            rest = list(stream)

    assert (first, held_back, rest) == ({"n": 1}, True, [{"n": 2, "done": True}])
    request = server.requests[0]
    sent = {name: request["headers"][name] for name in ("Authorization", "Accept", "X-Databricks-Workspace-Id")}
    assert (request["method"], request["path"], request["body"], sent) == (
        "POST",
        STREAM_PATH,
        {"question": "q"},
        {"Authorization": "Bearer test-token", "Accept": "text/event-stream", "X-Databricks-Workspace-Id": "1234"},
    )


def test_event_stream_reports_a_stream_that_ends_before_a_terminal_event():
    server = SseServer([sse_frame("progress", {"n": 1})])
    received = []
    with http_fixture_server(server) as host:
        with pytest.raises(StreamInterruptedError, match="stream ended before a terminal event"):
            for event in _open_json_stream(host):
                received.append(event)

    assert received == [{"n": 1}]


def test_open_event_stream_sends_the_request_once_when_the_connection_drops():
    attempts = []

    def drop_connection(h) -> None:
        attempts.append(h.path)
        h.connection.close()

    with http_fixture_server(drop_connection) as host:
        with pytest.raises(requests.ConnectionError):
            _open_json_stream(host)

    assert attempts == [STREAM_PATH]


def test_open_event_stream_reports_a_redirect_instead_of_following_it():
    attempts = []

    def redirect(h) -> None:
        attempts.append(h.path)
        h.send_response(307)
        h.send_header("Location", "/api/2.0/test/elsewhere")
        h.send_header("Content-Length", "0")
        h.end_headers()

    with http_fixture_server(redirect) as host:
        with pytest.raises(DatabricksError, match="redirected with HTTP 307 to /api/2.0/test/elsewhere"):
            _open_json_stream(host)

    assert attempts == [STREAM_PATH]


def test_open_event_stream_refuses_an_adapter_that_retries_the_request():
    attempts = []
    adapter = HTTPAdapter(max_retries=Retry(total=3, allowed_methods=None))

    with http_fixture_server(lambda h: attempts.append(h.path)) as host:
        with pytest.raises(ValueError, match="retries POST requests"):
            _open_json_stream(host, http_adapter=adapter)

    assert attempts == []


def test_event_stream_releases_the_connection_when_it_yields_the_terminal_event():
    server = SseServer([sse_frame("finished", {"done": True})])
    with http_fixture_server(server) as host:
        api = WorkspaceClient(host=host, token="test-token").api_client
        response = open_event_stream(api, "POST", STREAM_PATH, body={})
        stream = EventStream(response, convert=lambda frame: frame.json(), is_terminal=lambda event: event["done"])

        # No second next(), no close() and no with block.
        event = next(stream)

        assert (event, response.raw.closed) == ({"done": True}, True)


@pytest.mark.parametrize("legacy_read1", [False, True], ids=["urllib3-read1", "http-client-read1"])
@pytest.mark.parametrize(
    "error",
    [
        socket.timeout("read timed out"),
        OSError("socket closed"),
        HTTPException("bad response"),
        IncompleteRead(b"x", 2),
    ],
    ids=["socket-timeout", "os-error", "http-error", "incomplete-read"],
)
def test_event_stream_wraps_errors_from_both_read1_paths(legacy_read1, error):
    class FailingReader(io.BytesIO):
        # urllib3 1.x reads from http.client directly, so its exceptions are not normalized.
        def read1(self, size, **kwargs):
            if self.tell() == 0:
                return super().read1(size)
            raise error

    reader = FailingReader(sse_frame("progress", {"n": 1}))
    response = requests.Response()
    response.raw = SimpleNamespace(_fp=reader, close=reader.close) if legacy_read1 else reader
    stream = EventStream(response, convert=lambda frame: frame.json(), is_terminal=lambda event: False)

    first = next(stream)
    with pytest.raises(StreamInterruptedError) as raised:
        next(stream)

    assert (first, type(raised.value), raised.value.__cause__, reader.closed) == (
        {"n": 1},
        StreamInterruptedError,
        error,
        True,
    )


class _BodyWithoutRead1:
    """Stands in for a urllib3 1.x response, which has no read1 but wraps an http.client one that does."""

    def __init__(self, body: bytes):
        self._fp = io.BytesIO(body)


@pytest.mark.parametrize(
    "headers, pieces",
    [
        pytest.param({}, [b"data: x\n\n"], id="unencoded body is read as it arrives"),
        pytest.param({"Content-Encoding": "gzip"}, [b"d", b"a"], id="encoded body falls back to single bytes"),
    ],
)
def test_iter_bytes_without_read1_on_the_response(headers, pieces):
    response = SimpleNamespace(
        raw=_BodyWithoutRead1(b"data: x\n\n"),
        headers=headers,
        iter_content=lambda chunk_size: iter([b"d", b"a"]),
    )

    assert list(_iter_bytes(response)) == pieces
