import collections.abc
import functools
import io
import json
import logging
import os
import urllib.parse
from abc import ABC, abstractmethod
from datetime import date, datetime, timedelta
from enum import Enum
from types import TracebackType
from typing import Any, BinaryIO, Callable, Dict, Iterable, Iterator, List, Optional, Type, Union

import requests
import requests.adapters

from . import useragent
from .casing import Casing
from .clock import Clock, RealClock
from .errors import DatabricksError, _ErrorCustomizer, _Parser
from .logger import RoundTrip
from .retries import retried

logger = logging.getLogger("databricks.sdk")

# HTTP methods that are not safe to retry by default in the Databricks REST API.
_NON_IDEMPOTENT_HTTP_METHODS = frozenset({"POST"})

# Request timeout when Config.http_timeout_seconds is unset.
_DEFAULT_HTTP_TIMEOUT_SECONDS = 60


def _json_default(o: Any) -> Any:
    """``json.dumps`` ``default`` hook coercing SDK values into their wire form.

    Lets an open ``Any`` body field accept an SDK response passed straight into
    the next call (function chaining), which is otherwise not JSON serializable.
    """
    as_dict = getattr(o, "as_dict", None)
    if callable(as_dict):
        return as_dict()
    to_json_string = getattr(o, "ToJsonString", None)  # protobuf Timestamp/Duration, FieldMask
    if callable(to_json_string):
        return to_json_string()
    if isinstance(o, (datetime, date)):
        return o.isoformat()
    if isinstance(o, timedelta):
        return f"{o.total_seconds()}s"
    if isinstance(o, Enum):
        return o.value
    raise TypeError(f"Object of type {type(o).__name__} is not JSON serializable")


def _parse_host(host: str) -> urllib.parse.ParseResult:
    # Add a default scheme if it's missing
    if "://" not in host:
        host = "https://" + host
    return urllib.parse.urlparse(host)


def _fix_host_if_needed(host: Optional[str]) -> Optional[str]:
    if not host:
        return host

    o = _parse_host(host)
    # remove the port if it is 443 on https (the default). The port is always the last ":" part of the netloc,
    # so rsplit keeps IPv6 literals and userinfo intact.
    netloc = o.netloc
    if o.scheme == "https" and o.port == 443:
        netloc = netloc.rsplit(":", 1)[0]

    # Keep only the scheme and the host, like the Go SDK: request URLs are built by appending a path to the host.
    return urllib.parse.urlunparse((o.scheme, netloc, "", "", "", ""))


class _BaseClient:
    def __init__(
        self,
        debug_truncate_bytes: Optional[int] = None,
        retry_timeout_seconds: Optional[int] = None,
        user_agent_base: Optional[str] = None,
        header_factory: Optional[Callable[[], dict]] = None,
        max_connection_pools: Optional[int] = None,
        max_connections_per_pool: Optional[int] = None,
        pool_block: Optional[bool] = True,
        http_timeout_seconds: Optional[float] = None,
        extra_error_customizers: Optional[List[_ErrorCustomizer]] = None,
        debug_headers: Optional[bool] = False,
        clock: Optional[Clock] = None,
        streaming_buffer_size: int = 1024 * 1024,
        http_adapter: Optional[requests.adapters.BaseAdapter] = None,
        proxy_url: Optional[str] = None,
        proxy_username: Optional[str] = None,
        proxy_password: Optional[str] = None,
        proxy_auth_type: Optional[str] = None,
    ):  # 1MB
        """
        :param debug_truncate_bytes:
        :param retry_timeout_seconds:
        :param user_agent_base:
        :param header_factory: A function that returns a dictionary of headers to include in the request.
        :param max_connection_pools: Number of urllib3 connection pools to cache before discarding the least
            recently used pool. Python requests default value is 10.
        :param max_connections_per_pool: The maximum number of connections to save in the pool. Improves performance
            in multithreaded situations. For now, we're setting it to the same value as connection_pool_size.
        :param pool_block: If pool_block is False, then more connections will are created, but not saved after the
            first use. Blocks when no free connections are available. urllib3 ensures that no more than
            pool_maxsize connections are used at a time. Prevents platform from flooding. By default, requests library
            doesn't block.
        :param http_timeout_seconds:
        :param extra_error_customizers:
        :param debug_headers: Whether to include debug headers in the request log.
        :param clock: Clock object to use for time-related operations.
        :param streaming_buffer_size: The size of the buffer to use for streaming responses.
        :param http_adapter: Caller-owned requests transport shared by HTTP and HTTPS requests.
        :param proxy_url: URL of the HTTP/HTTPS proxy server.
        :param proxy_username: Username for proxy authentication.
        :param proxy_password: Password for proxy authentication.
        :param proxy_auth_type: Authentication scheme used by the proxy.
        """

        self._debug_truncate_bytes = debug_truncate_bytes or 96
        self._debug_headers = debug_headers
        self._retry_timeout_seconds = retry_timeout_seconds or 300
        self._user_agent_base = user_agent_base or useragent.to_string()
        self._header_factory = header_factory
        self._clock = clock or RealClock()
        self._session = requests.Session()
        self._session.auth = self._authenticate
        self._streaming_buffer_size = streaming_buffer_size

        self._proxy_url = proxy_url or os.environ.get("DATABRICKS_PROXY_URL")
        self._proxy_username = proxy_username or os.environ.get("DATABRICKS_PROXY_USERNAME")
        self._proxy_password = proxy_password or os.environ.get("DATABRICKS_PROXY_PASSWORD")
        self._proxy_auth_type = proxy_auth_type or os.environ.get("DATABRICKS_PROXY_AUTH_TYPE")

        if self._proxy_url:
            p_url = self._proxy_url
            if "://" not in p_url:
                p_url = "http://" + p_url

            if self._proxy_username:
                parsed = urllib.parse.urlparse(p_url)
                if "@" in parsed.netloc:
                    _, host_port = parsed.netloc.rsplit("@", 1)
                else:
                    host_port = parsed.netloc

                user = urllib.parse.quote(self._proxy_username, safe="")
                if self._proxy_password:
                    password = urllib.parse.quote(self._proxy_password, safe="")
                    user_part = f"{user}:{password}@"
                else:
                    user_part = f"{user}@"

                netloc = f"{user_part}{host_port}"
                p_url = urllib.parse.urlunparse(
                    (
                        parsed.scheme,
                        netloc,
                        parsed.path,
                        parsed.params,
                        parsed.query,
                        parsed.fragment,
                    )
                )

            self._session.proxies = {
                "http": p_url,
                "https": p_url,
            }

        # We don't use `max_retries` from HTTPAdapter to align with a more production-ready
        # retry strategy established in the Databricks SDK for Go. See _is_retryable and
        # @retried for more details.
        if http_adapter is None:
            http_adapter = requests.adapters.HTTPAdapter(
                pool_connections=max_connections_per_pool or 20,
                pool_maxsize=max_connection_pools or 20,
                pool_block=pool_block,
            )
        else:
            self._session.mount("http://", http_adapter)
        self._session.mount("https://", http_adapter)

        self._http_timeout_seconds = http_timeout_seconds or _DEFAULT_HTTP_TIMEOUT_SECONDS

        self._error_parser = _Parser(
            extra_error_customizers=extra_error_customizers,
            debug_headers=debug_headers,
        )

    def _authenticate(self, r: requests.PreparedRequest) -> requests.PreparedRequest:
        if self._header_factory:
            try:
                headers = self._header_factory()
            except requests.Timeout as err:
                # A token request timed out while this request was prepared, so this request was not sent.
                err._databricks_request_not_sent = True
                raise
            for k, v in headers.items():
                r.headers[k] = v
        return r

    @staticmethod
    def _fix_query_string(query: Optional[dict] = None) -> Optional[dict]:
        # Convert True -> "true" for Databricks APIs to understand booleans.
        # See: https://github.com/databricks/databricks-sdk-py/issues/142
        if query is None:
            return None
        with_fixed_bools = {k: v if type(v) is not bool else ("true" if v else "false") for k, v in query.items()}

        # Query parameters may be nested, e.g.
        # {'filter_by': {'user_ids': [123, 456]}}
        # The HTTP-compatible representation of this is
        # filter_by.user_ids=123&filter_by.user_ids=456
        # To achieve this, we convert the above dictionary to
        # {'filter_by.user_ids': [123, 456]}
        # See the following for more information:
        # https://cloud.google.com/endpoints/docs/grpc-service-config/reference/rpc/google.api#google.api.HttpRule
        def flatten_dict(d: Dict[str, Any]) -> Dict[str, Any]:
            for k1, v1 in d.items():
                if isinstance(v1, dict):
                    v1 = dict(flatten_dict(v1))
                    for k2, v2 in v1.items():
                        yield f"{k1}.{k2}", v2
                else:
                    yield k1, v1

        flattened = dict(flatten_dict(with_fixed_bools))
        return flattened

    @staticmethod
    def _is_seekable_stream(data) -> bool:
        # Duck typed, because requests reads any object that has read(), and upload wrappers often are not io.IOBase.
        seekable = getattr(data, "seekable", None)
        try:
            if callable(seekable) and not seekable():
                return False
            data.seek(data.tell())
        except (AttributeError, TypeError, ValueError, OSError):
            return False
        return True

    @staticmethod
    def _file_streams(files) -> list:
        # Mirrors how requests reads `files`: a value is a file object or a tuple whose second item is one.
        if not files:
            return []
        try:
            values = [value for _, value in requests.utils.to_key_val_list(files)]
            file_objects = [value[1] if isinstance(value, (tuple, list)) else value for value in values]
        except (TypeError, ValueError, IndexError):
            # requests rejects this shape itself, with its own error, before anything is sent.
            return []
        return [file_object for file_object in file_objects if hasattr(file_object, "read")]

    def do(
        self,
        method: str,
        url: str,
        query: Optional[dict] = None,
        headers: Optional[dict] = None,
        body: Optional[dict] = None,
        raw: bool = False,
        files=None,
        data=None,
        auth: Optional[Callable[[requests.PreparedRequest], requests.PreparedRequest]] = None,
        response_headers: Optional[List[str]] = None,
    ) -> Union[dict, list, BinaryIO]:
        if headers is None:
            headers = {}
        headers["User-Agent"] = self._user_agent_base

        # Wrap strings and bytes in a seekable stream so that we can rewind them.
        if isinstance(data, (str, bytes)):
            data = io.BytesIO(data.encode("utf-8") if isinstance(data, str) else data)
        # The stream check below and every attempt read `files`, so a one-shot iterator must be read only once.
        if isinstance(files, collections.abc.Iterator):
            files = list(files)

        is_retryable = functools.partial(self._is_retryable, method=method)
        # requests reads file objects in `files` while it builds the body, so a retry must rewind them as well.
        streams = ([data] if data else []) + self._file_streams(files)
        if not streams:
            # The request is not a stream.
            call = retried(
                timeout=timedelta(seconds=self._retry_timeout_seconds),
                is_retryable=is_retryable,
                clock=self._clock,
            )(self._perform)
        elif all(self._is_seekable_stream(stream) for stream in streams):
            # Keep track of the initial position of each stream so that we can rewind to it
            # if we need to retry the request.
            initial_positions = [(stream, stream.tell()) for stream in streams]

            def rewind():
                for stream, position in initial_positions:
                    logger.debug(f"Rewinding input data to offset {position} before retry")
                    stream.seek(position)

            call = retried(
                timeout=timedelta(seconds=self._retry_timeout_seconds),
                is_retryable=is_retryable,
                clock=self._clock,
                before_retry=rewind,
            )(self._perform)
        else:
            # Do not retry if the stream is not seekable. This is necessary to avoid bugs
            # where the retry doesn't re-read already read data from the stream.
            logger.debug(f"Retry disabled for non-seekable stream: types={[type(stream) for stream in streams]}")
            call = self._perform

        response = call(
            method,
            url,
            query=query,
            headers=headers,
            body=body,
            raw=raw,
            files=files,
            data=data,
            auth=auth,
        )

        resp = dict()
        for header in response_headers if response_headers else []:
            resp[header] = response.headers.get(Casing.to_header_case(header))
        if raw:
            streaming_response = _StreamingResponse(response)
            streaming_response.set_chunk_size(self._streaming_buffer_size)
            resp["contents"] = streaming_response
            return resp
        if not len(response.content):
            return resp

        json_response = response.json()
        if json_response is None:
            return resp

        if isinstance(json_response, list):
            return json_response

        return {**resp, **json_response}

    @staticmethod
    def _is_retryable(err: BaseException, method: Optional[str] = None) -> Optional[str]:
        # this method is Databricks-specific port of urllib3 retries
        # (see https://github.com/urllib3/urllib3/blob/main/src/urllib3/util/retry.py)
        # and Databricks SDK for Go retries
        # (see https://github.com/databricks/databricks-sdk-go/blob/main/apierr/errors.go)
        from urllib3.exceptions import ProxyError

        if isinstance(err, ProxyError):
            err = err.original_error
        if isinstance(err, requests.ConnectionError):
            # corresponds to `connection reset by peer` and `connection refused` errors from Go,
            # which are generally related to the temporary glitches in the networking stack,
            # also caused by endpoint protection software, like ZScaler, to drop connections while
            # not yet authenticated.
            #
            # return a simple string for debug log readability, as `raise TimeoutError(...) from err`
            # will bubble up the original exception in case we reach max retries.
            return "cannot connect"
        if isinstance(err, requests.Timeout):
            # corresponds to `TLS handshake timeout` and `i/o timeout` in Go.
            #
            # A connect timeout is a ConnectionError and returns above. Unless _authenticate marked the error as
            # raised before sending, the request was sent and the server may have executed it. Repeating a
            # non-idempotent method (POST) would apply its side effect twice.
            request_not_sent = getattr(err, "_databricks_request_not_sent", False)
            if method is not None and method.upper() in _NON_IDEMPOTENT_HTTP_METHODS and not request_not_sent:
                return None
            # return a simple string for debug log readability, as `raise TimeoutError(...) from err`
            # will bubble up the original exception in case we reach max retries.
            return "timeout"
        if isinstance(err, DatabricksError):
            message = str(err)
            transient_error_string_matches = [
                "com.databricks.backend.manager.util.UnknownWorkerEnvironmentException",
                "does not have any associated worker environments",
                "There is no worker environment with id",
                "Unknown worker environment",
                "ClusterNotReadyException",
                "Unexpected error",
                "Please try again later or try a faster operation.",
                "RPC token bucket limit has been exceeded",
            ]
            for substring in transient_error_string_matches:
                if substring not in message:
                    continue
                return f"matched {substring}"
        return None

    def _perform(
        self,
        method: str,
        url: str,
        query: Optional[dict] = None,
        headers: Optional[dict] = None,
        body: Optional[dict] = None,
        raw: bool = False,
        files=None,
        data=None,
        auth: Callable[[requests.PreparedRequest], requests.PreparedRequest] = None,
        timeout=None,
        allow_redirects: bool = True,
    ):
        json_data = None
        if body is not None and data is None and files is None:
            json_data = json.dumps(body, allow_nan=False, default=_json_default)
            headers = {"Content-Type": "application/json", **(headers or {})}
        response = self._session.request(
            method,
            url,
            params=self._fix_query_string(query),
            json=None if json_data is not None else body,
            headers=headers,
            files=files,
            data=json_data if json_data is not None else data,
            auth=auth,
            stream=raw,
            timeout=timeout if timeout is not None else self._http_timeout_seconds,
            allow_redirects=allow_redirects,
        )
        self._record_request_log(response, raw=raw, raw_request=data is not None or files is not None)
        error = self._error_parser.get_api_error(response)
        if error is not None:
            raise error from None

        return response

    def _record_request_log(self, response: requests.Response, raw: bool = False, *, raw_request: bool = False) -> None:
        if not logger.isEnabledFor(logging.DEBUG):
            return
        logger.debug(
            RoundTrip(
                response, self._debug_headers, self._debug_truncate_bytes, raw, raw_request=raw_request
            ).generate()
        )


class _RawResponse(ABC):
    @abstractmethod
    # follows Response signature: https://github.com/psf/requests/blob/main/src/requests/models.py#L799
    def iter_content(self, chunk_size: int = 1, decode_unicode: bool = False):
        pass

    @abstractmethod
    def close(self):
        pass


class _StreamingResponse(BinaryIO):
    _response: _RawResponse
    _buffer: bytes
    _content: Union[Iterator[bytes], None]
    _chunk_size: Union[int, None]
    _closed: bool = False

    def fileno(self) -> int:
        return 0

    def flush(self) -> int:  # type: ignore
        return 0

    def __init__(self, response: _RawResponse, chunk_size: Union[int, None] = None):
        self._response = response
        self._buffer = b""
        self._content = None
        self._chunk_size = chunk_size

    def _open(self) -> None:
        if self._closed:
            raise ValueError("I/O operation on closed file")
        if not self._content:
            self._content = self._response.iter_content(chunk_size=self._chunk_size, decode_unicode=False)

    def __enter__(self) -> BinaryIO:
        self._open()
        return self

    def set_chunk_size(self, chunk_size: Union[int, None]) -> None:
        self._chunk_size = chunk_size

    def close(self) -> None:
        self._response.close()
        self._closed = True

    def isatty(self) -> bool:
        return False

    def read(self, n: int = -1) -> bytes:
        """
        Read up to n bytes from the response stream. If n is negative, read
        until the end of the stream.
        """

        self._open()
        read_everything = n < 0
        remaining_bytes = n
        res = b""
        while remaining_bytes > 0 or read_everything:
            if len(self._buffer) == 0:
                try:
                    self._buffer = next(self._content)
                except StopIteration:
                    break
            bytes_available = len(self._buffer)
            to_read = bytes_available if read_everything else min(remaining_bytes, bytes_available)
            res += self._buffer[:to_read]
            self._buffer = self._buffer[to_read:]
            remaining_bytes -= to_read
        return res

    def readable(self) -> bool:
        return self._content is not None

    def readline(self, __limit: int = ...) -> bytes:
        raise NotImplementedError()

    def readlines(self, __hint: int = ...) -> List[bytes]:
        raise NotImplementedError()

    def seek(self, __offset: int, __whence: int = ...) -> int:
        raise NotImplementedError()

    def seekable(self) -> bool:
        return False

    def tell(self) -> int:
        raise NotImplementedError()

    def truncate(self, __size: Union[int, None] = ...) -> int:
        raise NotImplementedError()

    def writable(self) -> bool:
        return False

    def write(self, s: Union[bytes, bytearray]) -> int:  # type: ignore
        raise NotImplementedError()

    def writelines(self, lines: Iterable[bytes]) -> None:  # type: ignore
        raise NotImplementedError()

    def __next__(self) -> bytes:
        return self.read(1)

    def __iter__(self) -> Iterator[bytes]:
        return self._content

    def __exit__(
        self,
        t: Union[Type[BaseException], None],
        value: Union[BaseException, None],
        traceback: Union[TracebackType, None],
    ) -> None:
        self._content = None
        self._buffer = b""
        self.close()
