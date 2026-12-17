import io
import json
import logging
import random
import types
from contextlib import nullcontext
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from enum import Enum
from http.server import BaseHTTPRequestHandler
from typing import Callable, Iterator, List, Optional, Tuple, Type
from unittest.mock import Mock

import pytest
from requests import ConnectTimeout, PreparedRequest, ReadTimeout, Response

from databricks.sdk import errors, useragent
from databricks.sdk._base_client import _BaseClient, _json_default, _RawResponse, _StreamingResponse
from databricks.sdk.core import DatabricksError

from .clock import FakeClock
from .fixture_server import http_fixture_server


class DummyResponse(_RawResponse):
    _content: Iterator[bytes]
    _closed: bool = False

    def __init__(self, content: List[bytes]) -> None:
        super().__init__()
        self._content = iter(content)

    def iter_content(self, chunk_size: int = 1, decode_unicode=False) -> Iterator[bytes]:
        return self._content

    def close(self):
        self._closed = True

    def isClosed(self):
        return self._closed


def test_streaming_response_read(config):
    content = b"some initial binary data: \x00\x01"
    response = _StreamingResponse(DummyResponse([content]))
    assert response.read() == content


def test_streaming_response_read_partial(config):
    content = b"some initial binary data: \x00\x01"
    response = _StreamingResponse(DummyResponse([content]))
    assert response.read(8) == b"some ini"


def test_streaming_response_read_full(config):
    content = b"some initial binary data: \x00\x01"
    response = _StreamingResponse(DummyResponse([content, content]))
    assert response.read() == content + content


def test_streaming_response_read_closes(config):
    content = b"some initial binary data: \x00\x01"
    dummy_response = DummyResponse([content])
    with _StreamingResponse(dummy_response) as response:
        assert response.read() == content
    assert dummy_response.isClosed()


@pytest.mark.parametrize(
    "status_code,headers,body,expected_error",
    [
        (
            400,
            {},
            {
                "message": "errorMessage",
                "details": [
                    {
                        "type": "type.googleapis.com/google.rpc.ErrorInfo",
                        "reason": "error reason",
                        "domain": "error domain",
                        "metadata": {"etag": "error etag"},
                    },
                    {
                        "type": "wrong type",
                        "reason": "wrong reason",
                        "domain": "wrong domain",
                        "metadata": {"etag": "wrong etag"},
                    },
                ],
            },
            errors.BadRequest(
                "errorMessage",
                details=[
                    {
                        "type": "type.googleapis.com/google.rpc.ErrorInfo",
                        "reason": "error reason",
                        "domain": "error domain",
                        "metadata": {"etag": "error etag"},
                    }
                ],
            ),
        ),
        (
            401,
            {},
            {
                "error_code": "UNAUTHORIZED",
                "message": "errorMessage",
            },
            errors.Unauthenticated("errorMessage", error_code="UNAUTHORIZED"),
        ),
        (
            403,
            {},
            {
                "error_code": "FORBIDDEN",
                "message": "errorMessage",
            },
            errors.PermissionDenied("errorMessage", error_code="FORBIDDEN"),
        ),
        (
            429,
            {},
            {
                "error_code": "TOO_MANY_REQUESTS",
                "message": "errorMessage",
            },
            errors.TooManyRequests(
                "errorMessage",
                error_code="TOO_MANY_REQUESTS",
                retry_after_secs=1,
            ),
        ),
        (
            429,
            {"Retry-After": "100"},
            {
                "error_code": "TOO_MANY_REQUESTS",
                "message": "errorMessage",
            },
            errors.TooManyRequests(
                "errorMessage",
                error_code="TOO_MANY_REQUESTS",
                retry_after_secs=100,
            ),
        ),
        (
            503,
            {},
            {
                "error_code": "TEMPORARILY_UNAVAILABLE",
                "message": "errorMessage",
            },
            errors.TemporarilyUnavailable(
                "errorMessage",
                error_code="TEMPORARILY_UNAVAILABLE",
                retry_after_secs=1,
            ),
        ),
        (
            503,
            {"Retry-After": "100"},
            {
                "error_code": "TEMPORARILY_UNAVAILABLE",
                "message": "errorMessage",
            },
            errors.TemporarilyUnavailable(
                "errorMessage",
                error_code="TEMPORARILY_UNAVAILABLE",
                retry_after_secs=100,
            ),
        ),
        (
            404,
            {},
            {
                "scimType": "scim type",
                "detail": "detail",
                "status": "status",
            },
            errors.NotFound("scim type detail", error_code="SCIM_status"),
        ),
    ],
)
def test_error(requests_mock, status_code, headers, body, expected_error):
    client = _BaseClient(clock=FakeClock())
    requests_mock.get("/test", json=body, status_code=status_code, headers=headers)
    with pytest.raises(DatabricksError) as raised:
        client._perform("GET", "https://localhost/test", headers={"test": "test"})
    actual = raised.value
    assert isinstance(actual, type(expected_error))
    assert str(actual) == str(expected_error)
    assert actual.error_code == expected_error.error_code
    assert actual.retry_after_secs == expected_error.retry_after_secs
    expected_error_infos, actual_error_infos = (
        expected_error.get_error_info(),
        actual.get_error_info(),
    )
    assert len(expected_error_infos) == len(actual_error_infos)
    for expected, actual in zip(expected_error_infos, actual_error_infos):
        assert expected.type == actual.type
        assert expected.reason == actual.reason
        assert expected.domain == actual.domain
        assert expected.metadata == actual.metadata


@pytest.mark.parametrize(
    "method,options,status,body,outcome,expected_log",
    [
        pytest.param(
            "GET",
            {"raw": True},
            200,
            {"file": "contents"},
            nullcontext(),
            "GET /test\n< 200 OK\n< [raw stream]",
            id="streamed-json-file",
        ),
        pytest.param(
            "GET",
            {"raw": True},
            403,
            {"message": "denied"},
            pytest.raises(errors.PermissionDenied, match="denied"),
            'GET /test\n< 403 Forbidden\n< {\n<   "message": "denied"\n< }',
            id="streamed-json-error",
        ),
        pytest.param(
            "PUT",
            {"data": b"upload"},
            200,
            {"version": 1},
            nullcontext(),
            'PUT /test\n> [raw stream]\n< 200 OK\n< {\n<   "version": 1\n< }',
            id="buffered-upload-reply",
        ),
    ],
)
def test_raw_transfer_debug_log(requests_mock, caplog, method, options, status, body, outcome, expected_log):
    url = "https://localhost/test"
    requests_mock.register_uri(
        method,
        url,
        status_code=status,
        reason="Forbidden" if status == 403 else "OK",
        headers={"Content-Type": "application/json"},
        json=body,
    )
    caplog.set_level(logging.DEBUG, logger="databricks.sdk")

    with outcome:
        _BaseClient().do(method, url, **options)

    assert [r.getMessage() for r in caplog.records if r.name == "databricks.sdk"] == [expected_log]


def test_api_client_do_custom_headers(requests_mock):
    client = _BaseClient()
    requests_mock.get(
        "/test",
        json={"well": "done"},
        request_headers={"test": "test", "User-Agent": useragent.to_string()},
    )
    res = client.do("GET", "https://localhost/test", headers={"test": "test"})
    assert res == {"well": "done"}


@pytest.mark.parametrize(
    "status_code,include_retry_after",
    ((429, False), (429, True), (503, False), (503, True)),
)
def test_http_retry_after(status_code, include_retry_after):
    requests = []

    def inner(h: BaseHTTPRequestHandler):
        if len(requests) == 0:
            h.send_response(status_code)
            if include_retry_after:
                h.send_header("Retry-After", "1")
            h.send_header("Content-Type", "application/json")
            h.end_headers()
        else:
            h.send_response(200)
            h.send_header("Content-Type", "application/json")
            h.end_headers()
            h.wfile.write(b'{"foo": 1}')
        requests.append(h.requestline)

    with http_fixture_server(inner) as host:
        api_client = _BaseClient(clock=FakeClock())
        res = api_client.do("GET", f"{host}/foo")
        assert "foo" in res

    assert len(requests) == 2


def test_http_retry_after_wrong_format():
    requests = []

    def inner(h: BaseHTTPRequestHandler):
        if len(requests) == 0:
            h.send_response(429)
            h.send_header("Retry-After", "1.58")
            h.end_headers()
        else:
            h.send_response(200)
            h.send_header("Content-Type", "application/json")
            h.end_headers()
            h.wfile.write(b'{"foo": 1}')
        requests.append(h.requestline)

    with http_fixture_server(inner) as host:
        api_client = _BaseClient(clock=FakeClock())
        res = api_client.do("GET", f"{host}/foo")
        assert "foo" in res

    assert len(requests) == 2


def test_http_retried_exceed_limit():
    requests = []

    def inner(h: BaseHTTPRequestHandler):
        h.send_response(429)
        h.send_header("Retry-After", "1")
        h.end_headers()
        requests.append(h.requestline)

    with http_fixture_server(inner) as host:
        api_client = _BaseClient(retry_timeout_seconds=1, clock=FakeClock())
        with pytest.raises(TimeoutError):
            api_client.do("GET", f"{host}/foo")

    assert len(requests) == 1


def test_http_retried_on_match():
    requests = []

    def inner(h: BaseHTTPRequestHandler):
        if len(requests) == 0:
            h.send_response(400)
            h.end_headers()
            h.wfile.write(b'{"error_code": "abc", "message": "... ClusterNotReadyException ..."}')
        else:
            h.send_response(200)
            h.end_headers()
            h.wfile.write(b'{"foo": 1}')
        requests.append(h.requestline)

    with http_fixture_server(inner) as host:
        api_client = _BaseClient(clock=FakeClock())
        res = api_client.do("GET", f"{host}/foo")
        assert "foo" in res

    assert len(requests) == 2


def test_http_retried_on_tenant_id_403():
    requests = []

    def inner(h: BaseHTTPRequestHandler):
        if len(requests) == 0:
            h.send_response(403)
            h.end_headers()
            h.wfile.write(b"Failed to retrieve tenant ID for given token")
        else:
            h.send_response(200)
            h.end_headers()
            h.wfile.write(b'{"foo": 1}')
        requests.append(h.requestline)

    with http_fixture_server(inner) as host:
        api_client = _BaseClient(clock=FakeClock())
        res = api_client.do("GET", f"{host}/foo")
        assert "foo" in res

    assert len(requests) == 2


def test_http_not_retried_on_ordinary_403():
    requests = []

    def inner(h: BaseHTTPRequestHandler):
        if len(requests) == 0:
            h.send_response(403)
            h.end_headers()
            h.wfile.write(b'{"error_code": "PERMISSION_DENIED", "message": "User does not have permission"}')
        requests.append(h.requestline)

    with http_fixture_server(inner) as host:
        api_client = _BaseClient(clock=FakeClock())
        with pytest.raises(DatabricksError):
            api_client.do("GET", f"{host}/foo")

    assert len(requests) == 1


def test_http_not_retried_on_normal_errors():
    requests = []

    def inner(h: BaseHTTPRequestHandler):
        if len(requests) == 0:
            h.send_response(400)
            h.end_headers()
            h.wfile.write(b'{"error_code": "abc", "message": "something not found"}')
        requests.append(h.requestline)

    with http_fixture_server(inner) as host:
        api_client = _BaseClient(clock=FakeClock())
        with pytest.raises(DatabricksError):
            api_client.do("GET", f"{host}/foo")

    assert len(requests) == 1


def test_http_retried_on_connection_error():
    requests = []

    def inner(h: BaseHTTPRequestHandler):
        if len(requests) > 0:
            h.send_response(200)
            h.end_headers()
            h.wfile.write(b'{"foo": 1}')
        requests.append(h.requestline)

    with http_fixture_server(inner) as host:
        api_client = _BaseClient(clock=FakeClock())
        res = api_client.do("GET", f"{host}/foo")
        assert "foo" in res

    assert len(requests) == 2


@pytest.mark.parametrize(
    "chunk_size,expected_chunks,data_size",
    [
        (5, 20, 100),  # 100 / 5 bytes per chunk = 20 chunks
        (10, 10, 100),  # 100 / 10 bytes per chunk = 10 chunks
        (200, 1, 100),  # 100 / 200 bytes per chunk = 1 chunk
    ],
)
def test_streaming_response_chunk_size(chunk_size, expected_chunks, data_size):
    rng = random.Random(42)
    test_data = bytes(rng.getrandbits(8) for _ in range(data_size))

    content_chunks = []
    mock_response = Mock(spec=_RawResponse)

    def mock_iter_content(chunk_size: int, decode_unicode: bool):
        # Simulate how requests would chunk the data.
        for i in range(0, len(test_data), chunk_size):
            chunk = test_data[i : i + chunk_size]
            content_chunks.append(chunk)  # track chunks for verification
            yield chunk

    mock_response.iter_content = mock_iter_content
    stream = _StreamingResponse(mock_response)
    stream.set_chunk_size(chunk_size)

    # Read all data one byte at a time.
    received_data = b""
    while True:
        chunk = stream.read(1)
        if not chunk:
            break
        received_data += chunk

    assert received_data == test_data  # all data was received correctly
    assert len(content_chunks) == expected_chunks  # correct number of chunks
    assert all(len(c) <= chunk_size for c in content_chunks)  # chunks don't exceed size


def test_is_seekable_stream():
    client = _BaseClient()

    # Test various input types that are not streams.
    assert not client._is_seekable_stream(None)  # None
    assert not client._is_seekable_stream("string data")  # str
    assert not client._is_seekable_stream(b"binary data")  # bytes
    assert not client._is_seekable_stream(["list", "data"])  # list
    assert not client._is_seekable_stream(42)  # int

    # Test non-seekable stream.
    non_seekable = io.BytesIO(b"test data")
    non_seekable.seekable = lambda: False
    assert not client._is_seekable_stream(non_seekable)

    # Test seekable streams.
    assert client._is_seekable_stream(io.BytesIO(b"test data"))  # BytesIO
    assert client._is_seekable_stream(io.StringIO("test data"))  # StringIO

    # Test file objects.
    with open(__file__, "rb") as f:
        assert client._is_seekable_stream(f)  # File object

    # Test custom seekable stream.
    class CustomSeekableStream(io.IOBase):
        def seekable(self):
            return True

        def seek(self, offset, whence=0):
            return 0

        def tell(self):
            return 0

    assert client._is_seekable_stream(CustomSeekableStream())


class RetryTestCase:
    def __init__(
        self,
        data_provider: Callable,
        offset: Optional[int],
        expected_failure: bool,
        expected_result: bytes,
    ):
        self._data_provider = data_provider
        self._offset = offset
        self._expected_result = expected_result
        self._expected_failure = expected_failure

    def get_data(self):
        data = self._data_provider()
        if self._offset is not None:
            data.seek(self._offset)
        return data

    @classmethod
    def create_non_seekable_stream(cls, data: bytes):
        result = io.BytesIO(data)
        result.seekable = lambda: False  # makes the stream appear non-seekable
        return result


class MockSession:
    def __init__(self, failure_count: int, failure_provider: Callable[[], Response]):
        self._failure_count = failure_count
        self._received_requests: List[bytes] = []
        self._failure_provider = failure_provider

    @classmethod
    def raise_timeout_exception(cls):
        # A connect timeout is retried for every HTTP method, including the POST used below.
        raise ConnectTimeout("Fake timeout")

    @classmethod
    def return_retryable_response(cls):
        # fill response fields so that logging does not fail
        response = Response()
        response._content = b""
        response.status_code = 429
        response.headers = {"Retry-After": "1"}
        response.url = "http://test.com/"

        response.request = PreparedRequest()
        response.request.url = response.url
        response.request.method = "POST"
        response.request.headers = None
        response.request.body = b""
        return response

    # following the signature of Session.request()
    def request(
        self,
        method,
        url,
        params=None,
        data=None,
        headers=None,
        cookies=None,
        files=None,
        auth=None,
        timeout=None,
        allow_redirects=True,
        proxies=None,
        hooks=None,
        stream=None,
        verify=None,
        cert=None,
        json=None,
    ):
        request_body = data.read()

        if isinstance(request_body, str):
            request_body = request_body.encode("utf-8")  # to be able to compare with expected bytes

        self._received_requests.append(request_body)
        if self._failure_count > 0:
            self._failure_count -= 1
            return self._failure_provider()
            #
        else:
            # fill response fields so that logging does not fail
            response = Response()
            response._content = b""
            response.status_code = 200
            response.reason = "OK"
            response.url = url

            response.request = PreparedRequest()
            response.request.url = url
            response.request.method = method
            response.request.headers = headers
            response.request.body = data
            return response


@pytest.mark.parametrize(
    "test_case",
    [
        # bytes -> BytesIO
        RetryTestCase(lambda: b"0123456789", None, False, b"0123456789"),
        # str -> BytesIO
        RetryTestCase(lambda: "0123456789", None, False, b"0123456789"),
        # BytesIO directly
        RetryTestCase(lambda: io.BytesIO(b"0123456789"), None, False, b"0123456789"),
        # BytesIO directly with offset
        RetryTestCase(lambda: io.BytesIO(b"0123456789"), 4, False, b"456789"),
        # StringIO
        RetryTestCase(lambda: io.StringIO("0123456789"), None, False, b"0123456789"),
        # Non-seekable
        RetryTestCase(
            lambda: RetryTestCase.create_non_seekable_stream(b"0123456789"),
            None,
            True,
            b"0123456789",
        ),
    ],
)
@pytest.mark.parametrize(
    "failure",
    [
        [MockSession.raise_timeout_exception, ConnectTimeout],
        [MockSession.return_retryable_response, errors.TooManyRequests],
    ],
)
def test_rewind_seekable_stream(test_case: RetryTestCase, failure: Tuple[Callable[[], Response], Type]):
    failure_count = 2

    data = test_case.get_data()

    session = MockSession(failure_count, failure[0])
    client = _BaseClient()
    client._session = session

    def do():
        client.do("POST", "test.com/foo", data=data)

    if test_case._expected_failure:
        expected_attempts_made = 1
        exception_class = failure[1]
        with pytest.raises(exception_class):
            do()
    else:
        expected_attempts_made = failure_count + 1
        do()

    assert session._received_requests == [test_case._expected_result for _ in range(expected_attempts_made)]


class _FailOnceSession:
    """Session stub that raises the given exception on the first request and succeeds afterwards."""

    def __init__(self, exception: BaseException):
        self._exception = exception
        self.methods: List[str] = []
        self.bodies: List[Optional[bytes]] = []

    def request(self, method, url, **kwargs):
        self.methods.append(method)
        data = kwargs.get("data")
        self.bodies.append(data.read() if data is not None else None)
        if len(self.methods) == 1:
            raise self._exception
        response = Response()
        response._content = b""
        response.status_code = 200
        response.reason = "OK"
        response.url = url
        response.request = PreparedRequest()
        response.request.url = url
        response.request.method = method
        response.request.headers = kwargs.get("headers")
        response.request.body = b""
        return response


def _do_with_failing_session(method: str, exception: BaseException, data=None) -> _FailOnceSession:
    session = _FailOnceSession(exception)
    client = _BaseClient(clock=FakeClock())
    client._session = session
    client.do(method, "http://test.com/foo", data=data)
    return session


@pytest.mark.parametrize("method", ["POST", "post"])
def test_read_timeout_not_retried_for_non_idempotent_method(method):
    # The server may have received and executed the request. Repeating it without an
    # idempotency key would run the side effect twice, so the error surfaces unchanged.
    with pytest.raises(ReadTimeout):
        _do_with_failing_session(method, ReadTimeout("read timed out"))


@pytest.mark.parametrize("method", ["GET", "PUT", "PATCH", "DELETE"])
def test_read_timeout_retried_for_idempotent_method(method):
    session = _do_with_failing_session(method, ReadTimeout("read timed out"))
    assert session.methods == [method, method]


def test_read_timeout_not_retried_for_non_idempotent_method_with_stream_body():
    # The seekable-stream path in do() builds its own retry loop; it must apply the same rule.
    with pytest.raises(ReadTimeout):
        _do_with_failing_session("POST", ReadTimeout("read timed out"), data=io.BytesIO(b"payload"))


def test_read_timeout_retried_for_idempotent_method_with_stream_body():
    session = _do_with_failing_session("PUT", ReadTimeout("read timed out"), data=io.BytesIO(b"payload"))
    assert session.methods == ["PUT", "PUT"]
    # The stream is rewound before the retry, so both attempts send the full body.
    assert session.bodies == [b"payload", b"payload"]


@pytest.mark.parametrize("method", ["POST", "GET"])
def test_connect_timeout_retried_for_any_method(method):
    # The request never left the client, so repeating it is always safe.
    session = _do_with_failing_session(method, ConnectTimeout("connect timed out"))
    assert session.methods == [method, method]


class _TimeoutOnceHeaderFactory:
    """Header factory whose first token request times out."""

    def __init__(self):
        self.calls = 0

    def __call__(self) -> dict:
        self.calls += 1
        if self.calls == 1:
            raise ReadTimeout("token request timed out")
        return {"Authorization": "Bearer token"}


@pytest.mark.parametrize("method", ["POST", "GET"])
def test_token_request_timeout_retried_for_any_method(requests_mock, method):
    # The token request runs while the API request is prepared, so the API request was not sent yet.
    requests_mock.register_uri(method, "http://test.com/foo", json={"ok": True})
    header_factory = _TimeoutOnceHeaderFactory()
    client = _BaseClient(clock=FakeClock(), header_factory=header_factory)

    response = client.do(method, "http://test.com/foo")

    sent = [(r.method, r.headers.get("Authorization")) for r in requests_mock.request_history]
    assert (response, header_factory.calls, sent) == ({"ok": True}, 2, [(method, "Bearer token")])


def _multipart_body(name: str, content: bytes) -> bytes:
    return (
        b'--BOUNDARY\r\nContent-Disposition: form-data; name="'
        + name.encode()
        + b'"; filename="'
        + name.encode()
        + b'"\r\n\r\n'
        + content
        + b"\r\n--BOUNDARY--\r\n"
    )


class _DuckFile:
    """A seekable upload that is not an io.IOBase, like many framework upload wrappers."""

    def __init__(self, content: bytes):
        self._buffer = io.BytesIO(content)

    def read(self, *args):
        return self._buffer.read(*args)

    def seek(self, *args):
        return self._buffer.seek(*args)

    def tell(self):
        return self._buffer.tell()


class _ReadOnlyFile:
    """An upload that can only be read, so a retry cannot send it again."""

    def __init__(self, content: bytes):
        self._buffer = io.BytesIO(content)

    def read(self, *args):
        return self._buffer.read(*args)


class _BrokenPositionFile(io.BytesIO):
    """A readable upload whose `broken_method` raises `error`, so the SDK cannot tell how to rewind it."""

    def __init__(self, content: bytes, broken_method: str, error: Exception):
        super().__init__(content)
        self._broken_method = broken_method
        self._error = error

    def _check(self, method: str):
        if method == self._broken_method:
            raise self._error

    def seekable(self):
        self._check("seekable")
        return super().seekable()

    def seek(self, *args):
        self._check("seek")
        return super().seek(*args)

    def tell(self):
        self._check("tell")
        return super().tell()


@pytest.mark.parametrize(
    "upload, expected",
    [
        pytest.param(
            lambda: {"files": {"file": io.BytesIO(b"payload")}},
            ({"ok": True}, 2, [_multipart_body("file", b"payload")]),
            id="files-seekable",
        ),
        pytest.param(
            lambda: {"files": types.MappingProxyType({"file": io.BytesIO(b"payload")})},
            ({"ok": True}, 2, [_multipart_body("file", b"payload")]),
            id="files-mapping-not-dict",
        ),
        pytest.param(
            lambda: {"files": {"file": _DuckFile(b"payload")}},
            ({"ok": True}, 2, [_multipart_body("file", b"payload")]),
            id="files-seekable-not-iobase",
        ),
        pytest.param(
            lambda: {"files": {"file": _ReadOnlyFile(b"payload")}},
            ((ReadTimeout, ("token request timed out",)), 1, []),
            id="files-read-only",
        ),
        pytest.param(
            lambda: {"data": _DuckFile(b"payload")},
            ({"ok": True}, 2, [b"payload"]),
            id="data-seekable-not-iobase",
        ),
        pytest.param(
            lambda: {"files": {"file": RetryTestCase.create_non_seekable_stream(b"payload")}},
            ((ReadTimeout, ("token request timed out",)), 1, []),
            id="files-non-seekable",
        ),
        pytest.param(
            lambda: {"data": io.BytesIO(b"payload")},
            ({"ok": True}, 2, [b"payload"]),
            id="data-seekable",
        ),
        pytest.param(
            lambda: {"data": RetryTestCase.create_non_seekable_stream(b"payload")},
            ((ReadTimeout, ("token request timed out",)), 1, []),
            id="data-non-seekable",
        ),
    ],
)
def test_token_request_timeout_retry_uploads_whole_stream(requests_mock, upload, expected):
    # requests reads the upload before it asks for the token, so the retry must rewind the stream or not run.
    requests_mock.post("http://test.com/upload", json={"ok": True})
    header_factory = _TimeoutOnceHeaderFactory()
    client = _BaseClient(clock=FakeClock(), header_factory=header_factory)

    try:
        outcome = client.do("POST", "http://test.com/upload", **upload())
    except ReadTimeout as err:
        outcome = (type(err), err.args)

    def sent_body(request) -> bytes:
        body = request.body if isinstance(request.body, bytes) else request.body.read()
        boundary = request.headers.get("Content-Type", "").partition("boundary=")[2]
        return body.replace(boundary.encode(), b"BOUNDARY") if boundary else body

    sent = [sent_body(r) for r in requests_mock.request_history]
    assert (outcome, header_factory.calls, sent) == expected


@pytest.mark.parametrize(
    "status_code, upload, expected",
    [
        pytest.param(
            429,
            lambda: {"files": {"file": io.BytesIO(b"payload")}},
            ({"ok": True}, [_multipart_body("file", b"payload")] * 2),
            id="429-files-seekable",
        ),
        pytest.param(
            503,
            lambda: {"files": {"file": io.BytesIO(b"payload")}},
            ({"ok": True}, [_multipart_body("file", b"payload")] * 2),
            id="503-files-seekable",
        ),
        pytest.param(
            429,
            lambda: {"files": types.MappingProxyType({"file": io.BytesIO(b"payload")})},
            ({"ok": True}, [_multipart_body("file", b"payload")] * 2),
            id="429-files-mapping-not-dict",
        ),
        pytest.param(
            429,
            lambda: {"files": [("file", ("file", _DuckFile(b"payload")))]},
            ({"ok": True}, [_multipart_body("file", b"payload")] * 2),
            id="429-files-seekable-not-iobase",
        ),
        pytest.param(
            429,
            lambda: {"files": (pair for pair in [("file", io.BytesIO(b"payload"))])},
            ({"ok": True}, [_multipart_body("file", b"payload")] * 2),
            id="429-files-iterator",
        ),
        pytest.param(
            429,
            lambda: {"files": {"file": _BrokenPositionFile(b"payload", "seek", io.UnsupportedOperation("seek"))}},
            ((errors.TooManyRequests, ("slow down",)), [_multipart_body("file", b"payload")]),
            id="429-files-seek-unsupported",
        ),
        pytest.param(
            429,
            lambda: {"files": {"file": _BrokenPositionFile(b"payload", "seek", OSError("seek"))}},
            ((errors.TooManyRequests, ("slow down",)), [_multipart_body("file", b"payload")]),
            id="429-files-seek-oserror",
        ),
        pytest.param(
            429,
            lambda: {"files": {"file": _BrokenPositionFile(b"payload", "tell", ValueError("tell"))}},
            ((errors.TooManyRequests, ("slow down",)), [_multipart_body("file", b"payload")]),
            id="429-files-tell-valueerror",
        ),
        pytest.param(
            429,
            lambda: {"files": {"file": _BrokenPositionFile(b"payload", "tell", TypeError("tell"))}},
            ((errors.TooManyRequests, ("slow down",)), [_multipart_body("file", b"payload")]),
            id="429-files-tell-typeerror",
        ),
        pytest.param(
            429,
            lambda: {"files": {"file": _BrokenPositionFile(b"payload", "seekable", OSError("seekable"))}},
            ((errors.TooManyRequests, ("slow down",)), [_multipart_body("file", b"payload")]),
            id="429-files-seekable-oserror",
        ),
        pytest.param(
            429,
            lambda: {"files": {"file": RetryTestCase.create_non_seekable_stream(b"payload")}},
            ((errors.TooManyRequests, ("slow down",)), [_multipart_body("file", b"payload")]),
            id="429-files-non-seekable",
        ),
        pytest.param(
            503,
            lambda: {"files": {"file": _ReadOnlyFile(b"payload")}},
            ((errors.TemporarilyUnavailable, ("slow down",)), [_multipart_body("file", b"payload")]),
            id="503-files-read-only",
        ),
    ],
)
def test_retry_after_error_response_uploads_whole_file(requests_mock, status_code, upload, expected):
    # requests reads file objects in `files` while it builds each attempt, so a retry must rewind them or not run.
    requests_mock.post(
        "http://test.com/upload",
        [
            {"status_code": status_code, "headers": {"Retry-After": "1"}, "json": {"message": "slow down"}},
            {"json": {"ok": True}},
        ],
    )
    client = _BaseClient(clock=FakeClock())

    try:
        outcome = client.do("POST", "http://test.com/upload", **upload())
    except DatabricksError as err:
        outcome = (type(err), err.args)

    def sent_body(request) -> bytes:
        boundary = request.headers["Content-Type"].partition("boundary=")[2]
        return request.body.replace(boundary.encode(), b"BOUNDARY")

    assert (outcome, [sent_body(r) for r in requests_mock.request_history]) == expected


def test_is_retryable_without_method_keeps_timeouts_retryable():
    # Callers outside do() classify errors without an HTTP method; they keep the broad behavior.
    assert _BaseClient._is_retryable(ReadTimeout("read timed out")) == "timeout"


@dataclass
class _Chained:
    field: str
    nested: "Optional[_Chained]" = None
    extra: Optional[object] = None

    def as_dict(self) -> dict:
        body = {"field": self.field}
        if self.nested is not None:
            body["nested"] = self.nested
        if self.extra is not None:
            body["extra"] = self.extra
        return body


class _Color(Enum):
    RED = "red"


class _StubTs:
    def ToJsonString(self) -> str:
        return "1970-01-01T00:00:00Z"


@pytest.mark.parametrize(
    "value,expected",
    [
        (_Chained("a"), {"field": "a"}),
        (_Chained("a", nested=_Chained("b")), {"field": "a", "nested": _Chained("b")}),
        (_Color.RED, "red"),
        (datetime(2026, 7, 27, tzinfo=timezone.utc), "2026-07-27T00:00:00+00:00"),
        (timedelta(seconds=90), "90.0s"),
        (_StubTs(), "1970-01-01T00:00:00Z"),
    ],
)
def test_json_default_coerces_non_serializable_values(value, expected):
    assert _json_default(value) == expected


def test_json_default_rejects_unknown_type():
    with pytest.raises(TypeError):
        _json_default(object())


@pytest.mark.parametrize(
    "content,expected_content",
    [
        (_Chained("a", nested=_Chained("b")), {"field": "a", "nested": {"field": "b"}}),
        (
            _Chained("a", extra={"when": datetime(2026, 7, 27, tzinfo=timezone.utc), "color": _Color.RED}),
            {"field": "a", "extra": {"when": "2026-07-27T00:00:00+00:00", "color": "red"}},
        ),
    ],
)
def test_do_serializes_body_with_default_hook(requests_mock, content, expected_content):
    client = _BaseClient()
    requests_mock.post("https://localhost/test", json={"ok": True})

    res = client.do("POST", "https://localhost/test", body={"content": content})

    assert res == {"ok": True}
    sent = requests_mock.last_request
    assert sent.headers["Content-Type"] == "application/json"
    assert json.loads(sent.body) == {"content": expected_content}
