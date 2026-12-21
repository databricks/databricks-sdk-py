import contextlib
import http.client
import itertools
import os
import queue
import socket
import socketserver
import sys
import threading
import time
import types

import grpc
import pytest

from databricks.sdk import WorkspaceClient
from databricks.sdk._sandbox_grpc import sandbox_service_pb2 as pb
from databricks.sdk._sandbox_grpc import sandbox_service_pb2_grpc as pb_grpc
from databricks.sdk.credentials_provider import credentials_strategy
from databricks.sdk.mixins import sandbox as sandbox_mod
from databricks.sdk.mixins.sandbox import (
    _CHUNKED,
    Forward,
    PtySize,
    SandboxExt,
    StreamMode,
    _client_uid,
    _parse_request,
    _RequestBody,
    _rewrite_head,
    _Target,
)

# The fakes below stand in for the authenticated gRPC channel and stub so these
# unit tests exercise execute_command's routing, streaming, retry, and channel
# lifecycle without opening a real network connection.


class _FakeApiClient:
    def __init__(self, http_timeout_seconds=None):
        self._cfg = types.SimpleNamespace(http_timeout_seconds=http_timeout_seconds)


class _FakeChannel:
    def __init__(self, on_close=None):
        self.closed = 0
        self._on_close = on_close

    def close(self):
        self.closed += 1
        if self._on_close is not None:
            self._on_close()


def _response(seq, **event):
    return pb.ExecuteCommandResponse(process_event=pb.ProcessEvent(**event), sequence_number=seq)


def test_stream_input_sends_start_data_close_and_closes_channel(monkeypatch):
    channel = _FakeChannel()
    captured = {}

    class _FakeStub:
        def __init__(self, ch):
            pass

        def StreamInput(self, request_iterator, metadata=None):
            captured["requests"] = list(request_iterator)
            captured["metadata"] = metadata
            return pb.StreamInputResponse()

    monkeypatch.setattr(sandbox_mod, "open_channel", lambda cfg: channel)
    monkeypatch.setattr(pb_grpc, "SandboxServiceStub", _FakeStub)

    resp = SandboxExt(_FakeApiClient())._stream_input("sandboxes/s1", "cmd-1", [b"a", b"bc"])

    assert isinstance(resp, pb.StreamInputResponse)
    reqs = captured["requests"]
    assert [r.WhichOneof("event") for r in reqs] == ["start", "data", "data", "close"]
    assert reqs[0].start.command_id == "cmd-1"
    assert [reqs[1].data.data, reqs[2].data.data] == [b"a", b"bc"]
    assert captured["metadata"] == (("x-databricks-sandbox-name", "sandboxes/s1"),)
    assert channel.closed == 1


def test_stream_input_omits_close_when_disabled(monkeypatch):
    channel = _FakeChannel()
    captured = {}

    class _FakeStub:
        def __init__(self, ch):
            pass

        def StreamInput(self, request_iterator, metadata=None):
            captured["requests"] = list(request_iterator)
            return pb.StreamInputResponse()

    monkeypatch.setattr(sandbox_mod, "open_channel", lambda cfg: channel)
    monkeypatch.setattr(pb_grpc, "SandboxServiceStub", _FakeStub)

    SandboxExt(_FakeApiClient())._stream_input("sandboxes/s1", "cmd-1", [b"x"], close_stdin=False)

    assert [r.WhichOneof("event") for r in captured["requests"]] == ["start", "data"]
    assert channel.closed == 1


class _RpcError(grpc.RpcError):
    def __init__(self, code):
        self._code = code

    def code(self):
        return self._code


def _stream(items):
    """Yield ``items`` in order, raising any exception and running any callable
    (used to block the stream until the test releases it)."""
    for item in items:
        if isinstance(item, Exception):
            raise item
        if callable(item):
            item()
            continue
        yield item


def _attach_response(seq, **event):
    return pb.AttachCommandResponse(process_event=pb.ProcessEvent(**event), sequence_number=seq)


def _install_stub(
    monkeypatch,
    *,
    execute=(),
    attach=(),
    input_error=None,
    input_gate=None,
    input_fails_fast=False,
    on_channel_close=None,
    resize_error=None,
):
    """Fake the channel and stub; return a dict capturing the requests sent.

    ``input_error``, if set, is raised by StreamInput: after it reads the input,
    or before reading anything when ``input_fails_fast``. ``input_gate``, if set,
    makes StreamInput wait on it before reading. ``on_channel_close``, if set, is
    called when any channel is closed - used to model a gRPC read that unblocks
    when the channel is torn down."""
    captured = {"channels": [], "attach_requests": [], "input_calls": 0, "resize_calls": []}

    def new_channel(cfg):
        channel = _FakeChannel(on_channel_close)
        captured["channels"].append(channel)
        return channel

    class _FakeStub:
        def __init__(self, ch):
            pass

        def ExecuteCommand(self, request, metadata=None):
            captured["execute_request"] = request
            return _stream(execute)

        def AttachCommand(self, request, metadata=None):
            captured["attach_requests"].append(request)
            return _stream(attach)

        def StreamInput(self, request_iterator, metadata=None):
            captured["input_calls"] += 1
            if input_fails_fast:
                raise input_error
            if input_gate is not None:
                input_gate.wait()
            captured["input_requests"] = list(request_iterator)
            if input_error is not None:
                raise input_error
            return pb.StreamInputResponse()

        def ResizeCommand(self, request, metadata=None, timeout=None):
            captured["resize_calls"].append((request, metadata, timeout))
            if resize_error is not None:
                raise resize_error
            return pb.ResizeCommandResponse()

    monkeypatch.setattr(sandbox_mod, "open_channel", new_channel)
    monkeypatch.setattr(pb_grpc, "SandboxServiceStub", _FakeStub)
    return captured


def _start(seq=1, command_id="cmd-1", pid=7):
    return _response(seq, start=pb.StartEvent(pid=pid, command_id=command_id))


def test_execute_command_splits_output_and_returns_exit_code(monkeypatch):
    captured = _install_stub(
        monkeypatch,
        execute=[
            _start(),
            _response(2, data=pb.DataEvent(stdout=b"hello\n")),
            _response(3, data=pb.DataEvent(stderr=b"oops\n")),
            _response(4, data=pb.DataEvent(stdout=b"bye\n")),
            _response(5, end=pb.EndEvent(exit_code=3)),
        ],
    )

    process = SandboxExt(_FakeApiClient()).execute_command(
        "sandboxes/s1", "/bin/bash", args=["-c", "x"], envs={"K": "v"}
    )

    assert process.command_id == "cmd-1"
    assert process.wait() == 3
    assert process.exit_code == 3
    assert process.pid == 7
    assert list(process.stdout) == ["hello\n", "bye\n"]
    assert process.stderr.read() == "oops\n"
    assert captured["execute_request"].cmd == "/bin/bash"
    assert list(captured["execute_request"].args) == ["-c", "x"]
    assert dict(captured["execute_request"].envs) == {"K": "v"}
    assert all(channel.closed == 1 for channel in captured["channels"])


def test_execute_command_decodes_characters_split_across_chunks(monkeypatch):
    snowman = "☃".encode("utf-8")
    _install_stub(
        monkeypatch,
        execute=[
            _start(),
            _response(2, data=pb.DataEvent(stdout=snowman[:1])),
            _response(3, data=pb.DataEvent(stdout=snowman[1:])),
            _response(4, end=pb.EndEvent(exit_code=0)),
        ],
    )

    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    assert process.stdout.read() == "☃"


def test_execute_command_returns_bytes_when_text_is_false(monkeypatch):
    _install_stub(
        monkeypatch,
        execute=[_start(), _response(2, data=pb.DataEvent(stdout=b"\xff")), _response(3, end=pb.EndEvent(exit_code=0))],
    )

    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd", text=False)

    assert process.stdout.read() == b"\xff"


def test_execute_command_stream_modes(monkeypatch):
    events = [
        _start(),
        _response(2, data=pb.DataEvent(stdout=b"out ")),
        _response(3, data=pb.DataEvent(stderr=b"err")),
        _response(4, end=pb.EndEvent(exit_code=0)),
    ]
    _install_stub(monkeypatch, execute=events)
    api = SandboxExt(_FakeApiClient())

    merged = api.execute_command("s", "cmd", stderr=StreamMode.STDOUT)
    assert merged.stdout.read() == "out err"
    assert merged.stderr.read() == ""

    discarded = api.execute_command("s", "cmd", stdout=StreamMode.DEVNULL, stderr=StreamMode.DEVNULL)
    assert discarded.wait() == 0
    assert discarded.stdout.read() == ""
    assert discarded.stderr.read() == ""


def test_execute_command_rejects_stdout_redirected_to_stdout(monkeypatch):
    _install_stub(monkeypatch, execute=[_start(), _response(2, end=pb.EndEvent(exit_code=0))])

    with pytest.raises(ValueError, match="only valid for stderr"):
        SandboxExt(_FakeApiClient()).execute_command("s", "cmd", stdout=StreamMode.STDOUT)


def test_execute_command_requires_a_start_event(monkeypatch):
    _install_stub(monkeypatch, execute=[_response(1, end=pb.EndEvent(exit_code=0))])

    with pytest.raises(RuntimeError, match="expected a start event"):
        SandboxExt(_FakeApiClient()).execute_command("s", "cmd")


@pytest.mark.parametrize(
    "pty, expected_request",
    [
        (None, pb.ExecuteCommandRequest(cmd="/bin/bash")),
        (
            PtySize(cols=120, rows=40),
            pb.ExecuteCommandRequest(cmd="/bin/bash", pty=pb.PtyConfig(cols=120, rows=40)),
        ),
    ],
    ids=["without_pty", "with_pty"],
)
def test_execute_command_sends_the_pty_size(monkeypatch, pty, expected_request):
    captured = _install_stub(monkeypatch, execute=[_start(), _response(2, end=pb.EndEvent(exit_code=0))])

    SandboxExt(_FakeApiClient()).execute_command("sandboxes/s1", "/bin/bash", pty=pty).wait()

    assert captured["execute_request"] == expected_request


@pytest.mark.parametrize(
    "chunks, expected",
    [
        ([b"a\r\nb"], ("a\r\nb", "")),
        ([b"caf\xc3", b"\xa9"], ("café", "")),
    ],
    ids=["terminal_line_endings", "character_split_across_events"],
)
def test_pty_output_is_read_from_stdout(monkeypatch, chunks, expected):
    events = [_response(i + 2, data=pb.DataEvent(pty=chunk)) for i, chunk in enumerate(chunks)]
    _install_stub(
        monkeypatch,
        execute=[_start(), *events, _response(len(chunks) + 2, end=pb.EndEvent(exit_code=0))],
    )

    process = SandboxExt(_FakeApiClient()).execute_command("sandboxes/s1", "/bin/bash", pty=PtySize(80, 24))

    assert (process.stdout.read(), process.stderr.read()) == expected


@pytest.mark.parametrize("stderr", [StreamMode.DEVNULL, StreamMode.STDOUT])
def test_execute_command_with_pty_rejects_a_stderr_mode(monkeypatch, stderr):
    captured = _install_stub(monkeypatch, execute=[_start()])

    with pytest.raises(ValueError, match="stderr"):
        SandboxExt(_FakeApiClient()).execute_command("sandboxes/s1", "/bin/bash", pty=PtySize(80, 24), stderr=stderr)

    assert "execute_request" not in captured


def test_stdin_close_raises_for_a_pty_command(monkeypatch):
    exit_now = threading.Event()
    captured = _install_stub(monkeypatch, execute=[_start(), exit_now.wait, _response(2, end=pb.EndEvent(exit_code=0))])
    process = SandboxExt(_FakeApiClient()).execute_command("sandboxes/s1", "/bin/bash", pty=PtySize(80, 24))

    with pytest.raises(ValueError, match=r"\\x04"):
        process.stdin.close()
    process.stdin.write("exit\r")  # stdin stays usable after the refusal
    exit_now.set()

    assert process.wait() == 0
    process.stdin._sender.join(timeout=5)  # the fake StreamInput finishes once exit releases stdin
    # The input stream closes only when the command exits, after the refused close().
    requests = captured["input_requests"]
    assert [r.WhichOneof("event") for r in requests] == ["start", "data", "close"]
    assert requests[1].data.data == b"exit\r"


def test_stdin_close_is_a_no_op_after_a_pty_command_exits(monkeypatch):
    _install_stub(monkeypatch, execute=[_start(), _response(2, end=pb.EndEvent(exit_code=0))])
    process = SandboxExt(_FakeApiClient()).execute_command("sandboxes/s1", "/bin/bash", pty=PtySize(80, 24))

    assert process.wait() == 0
    process.stdin.close()


def test_connected_handle_refuses_stdin_close_once_pty_output_arrives(monkeypatch):
    exit_now = threading.Event()
    _install_stub(
        monkeypatch,
        attach=[
            _attach_response(1, start=pb.StartEvent(pid=9, command_id="cmd-1")),
            _attach_response(2, data=pb.DataEvent(pty=b"$ ")),
            exit_now.wait,
            _attach_response(3, end=pb.EndEvent(exit_code=0)),
        ],
    )
    process = SandboxExt(_FakeApiClient()).connect_command("sandboxes/s1", "cmd-1")

    assert process.stdout.read1(timeout=5) == "$ "
    with pytest.raises(ValueError, match=r"\\x04"):
        process.stdin.close()
    exit_now.set()
    assert process.wait() == 0


def test_connected_handle_closes_stdin_when_closed_before_pty_output(monkeypatch):
    output_ready = threading.Event()
    _install_stub(
        monkeypatch,
        attach=[
            _attach_response(1, start=pb.StartEvent(pid=9, command_id="cmd-1")),
            output_ready.wait,
            _attach_response(2, data=pb.DataEvent(pty=b"$ ")),
            _attach_response(3, end=pb.EndEvent(exit_code=0)),
        ],
    )
    process = SandboxExt(_FakeApiClient()).connect_command("sandboxes/s1", "cmd-1")

    # A pipe-mode attach (e.g. `wc -l`) must be able to send end-of-file, so close() cannot refuse
    # before the handle has seen PTY output; the handle then rejects later input.
    process.stdin.close()
    with pytest.raises(ValueError, match="stdin is closed"):
        process.stdin.write("ls\r")
    output_ready.set()
    assert process.wait() == 0


@pytest.mark.parametrize(
    "http_timeout_seconds, expected_timeout",
    [(None, 60), (7.5, 7.5)],
    ids=["config_unset", "config_set"],
)
def test_resize_sends_the_request_bounded_by_the_http_timeout(monkeypatch, http_timeout_seconds, expected_timeout):
    exit_now = threading.Event()
    captured = _install_stub(monkeypatch, execute=[_start(), exit_now.wait, _response(2, end=pb.EndEvent(exit_code=0))])
    api = SandboxExt(_FakeApiClient(http_timeout_seconds=http_timeout_seconds))
    process = api.execute_command("sandboxes/s1", "/bin/bash", pty=PtySize(80, 24))

    process.resize(cols=200, rows=60)

    assert captured["resize_calls"] == [
        (
            pb.ResizeCommandRequest(command_id="cmd-1", cols=200, rows=60),
            (("x-databricks-sandbox-name", "sandboxes/s1"),),
            expected_timeout,
        )
    ]
    assert captured["channels"][-1].closed == 1  # the per-call channel is released
    exit_now.set()
    assert process.wait() == 0


@pytest.mark.parametrize(
    "code",
    [grpc.StatusCode.INVALID_ARGUMENT, grpc.StatusCode.FAILED_PRECONDITION, grpc.StatusCode.DEADLINE_EXCEEDED],
)
def test_resize_raises_the_server_error(monkeypatch, code):
    exit_now = threading.Event()
    captured = _install_stub(
        monkeypatch,
        execute=[_start(), exit_now.wait, _response(2, end=pb.EndEvent(exit_code=0))],
        resize_error=_RpcError(code),
    )
    process = SandboxExt(_FakeApiClient()).execute_command("sandboxes/s1", "/bin/bash", pty=PtySize(80, 24))

    with pytest.raises(grpc.RpcError) as raised:
        process.resize(0, 24)

    assert raised.value.code() == code
    assert len(captured["resize_calls"]) == 1  # not retried
    assert captured["channels"][-1].closed == 1  # the per-call channel is released on failure too
    exit_now.set()
    assert process.wait() == 0


def test_stdin_sends_writes_then_end_of_file(monkeypatch):
    input_sent = threading.Event()
    captured = _install_stub(
        monkeypatch,
        execute=[
            _start(),
            input_sent.wait,
            _response(2, data=pb.DataEvent(stdout=b"ab")),
            _response(3, end=pb.EndEvent(exit_code=0)),
        ],
    )

    process = SandboxExt(_FakeApiClient()).execute_command("sandboxes/s1", "/bin/cat")
    process.stdin.write("a")
    process.stdin.write(b"b")
    process.stdin.close()
    input_sent.set()

    assert process.stdout.read() == "ab"
    requests = captured["input_requests"]
    assert [r.WhichOneof("event") for r in requests] == ["start", "data", "data", "close"]
    assert requests[0].start.command_id == "cmd-1"
    assert [requests[1].data.data, requests[2].data.data] == [b"a", b"b"]
    with pytest.raises(ValueError, match="stdin is closed"):
        process.stdin.write("c")


def test_stdin_left_open_is_closed_when_the_command_exits(monkeypatch):
    input_written = threading.Event()
    captured = _install_stub(
        monkeypatch,
        execute=[_start(), input_written.wait, _response(2, end=pb.EndEvent(exit_code=0))],
    )

    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")
    process.stdin.write("partial")
    input_written.set()

    assert process.wait() == 0
    process.stdin._sender.join(timeout=5)
    assert [r.WhichOneof("event") for r in captured["input_requests"]] == ["start", "data", "close"]
    with pytest.raises(ValueError, match="stdin is closed"):
        process.stdin.write("more")
    process.stdin.close()


def test_stdin_write_after_the_command_exits_raises(monkeypatch):
    captured = _install_stub(monkeypatch, execute=[_start(), _response(2, end=pb.EndEvent(exit_code=0))])

    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")
    process.wait()

    with pytest.raises(ValueError, match="stdin is closed"):
        process.stdin.write("too late")
    assert "input_requests" not in captured


def test_stdin_failure_surfaces_from_close(monkeypatch):
    release = threading.Event()
    _install_stub(
        monkeypatch,
        execute=[_start(), release.wait, _response(2, end=pb.EndEvent(exit_code=0))],
        input_error=_RpcError(grpc.StatusCode.PERMISSION_DENIED),
    )

    process = SandboxExt(_FakeApiClient()).execute_command("s", "/bin/cat")
    process.stdin.write("data")

    with pytest.raises(grpc.RpcError):
        process.stdin.close()
    release.set()
    assert process.wait() == 0


def test_concurrent_stdin_writes_share_one_input_stream(monkeypatch):
    release = threading.Event()
    captured = _install_stub(monkeypatch, execute=[_start(), release.wait, _response(2, end=pb.EndEvent(exit_code=0))])
    process = SandboxExt(_FakeApiClient()).execute_command("s", "/bin/cat")

    writers = [threading.Thread(target=process.stdin.write, args=(f"{i}\n",)) for i in range(20)]
    for writer in writers:
        writer.start()
    for writer in writers:
        writer.join(timeout=5)
    process.stdin.close()
    release.set()

    assert captured["input_calls"] == 1
    sent = sorted(r.data.data for r in captured["input_requests"] if r.WhichOneof("event") == "data")
    assert sent == sorted(f"{i}\n".encode() for i in range(20))
    assert process.wait() == 0


def test_stdin_write_blocks_while_input_is_backed_up(monkeypatch):
    input_gate = threading.Event()
    release = threading.Event()
    captured = _install_stub(
        monkeypatch,
        execute=[_start(), release.wait, _response(2, end=pb.EndEvent(exit_code=0))],
        input_gate=input_gate,
    )
    process = SandboxExt(_FakeApiClient()).execute_command("s", "/bin/cat")

    def write_past_the_buffer():
        for i in range(sandbox_mod._STDIN_BUFFERED_CHUNKS + 1):
            process.stdin.write(f"{i}")

    writer = threading.Thread(target=write_past_the_buffer)
    writer.start()
    writer.join(timeout=0.5)
    assert writer.is_alive()

    input_gate.set()
    writer.join(timeout=5)
    assert not writer.is_alive()
    process.stdin.close()
    release.set()
    sent = [r for r in captured["input_requests"] if r.WhichOneof("event") == "data"]
    assert len(sent) == sandbox_mod._STDIN_BUFFERED_CHUNKS + 1


def test_stdin_send_failure_unblocks_a_waiting_write(monkeypatch):
    release = threading.Event()
    _install_stub(
        monkeypatch,
        execute=[_start(), release.wait, _response(2, end=pb.EndEvent(exit_code=0))],
        input_error=_RpcError(grpc.StatusCode.PERMISSION_DENIED),
        input_fails_fast=True,
    )
    process = SandboxExt(_FakeApiClient()).execute_command("s", "/bin/cat")
    errors = []

    def write_until_it_fails():
        try:
            for i in range(sandbox_mod._STDIN_BUFFERED_CHUNKS * 4):
                process.stdin.write(f"{i}")
        except grpc.RpcError as e:
            errors.append(e)

    writer = threading.Thread(target=write_until_it_fails)
    writer.start()
    writer.join(timeout=5)
    release.set()

    assert not writer.is_alive()
    assert [e.code() for e in errors] == [grpc.StatusCode.PERMISSION_DENIED]


def test_execute_command_raises_when_the_command_cannot_start(monkeypatch):
    captured = _install_stub(monkeypatch, execute=[_RpcError(grpc.StatusCode.NOT_FOUND)])

    with pytest.raises(grpc.RpcError) as error:
        SandboxExt(_FakeApiClient()).execute_command("sandboxes/missing", "cmd")

    assert error.value.code() == grpc.StatusCode.NOT_FOUND
    assert len(captured["channels"]) == 1
    assert captured["channels"][0].closed == 1


def test_execute_command_resumes_after_a_dropped_connection(monkeypatch):
    captured = _install_stub(
        monkeypatch,
        execute=[
            _start(),
            _response(2, data=pb.DataEvent(stdout=b"one ")),
            _RpcError(grpc.StatusCode.UNAVAILABLE),
        ],
        attach=[
            _attach_response(3, data=pb.DataEvent(stdout=b"two")),
            _attach_response(4, end=pb.EndEvent(exit_code=0)),
        ],
    )

    process = SandboxExt(_FakeApiClient()).execute_command("sandboxes/s1", "cmd")

    assert process.stdout.read() == "one two"
    assert process.wait() == 0
    [attach_request] = captured["attach_requests"]
    assert attach_request.command_id == "cmd-1"
    assert attach_request.last_sequence_number == 2


def test_execute_command_resumes_after_a_drop_right_after_start(monkeypatch):
    captured = _install_stub(
        monkeypatch,
        execute=[_start(), _RpcError(grpc.StatusCode.UNAVAILABLE)],
        attach=[
            _attach_response(2, data=pb.DataEvent(stdout=b"late")),
            _attach_response(3, end=pb.EndEvent(exit_code=0)),
        ],
    )

    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    assert process.stdout.read() == "late"
    assert process.wait() == 0
    [attach_request] = captured["attach_requests"]
    assert attach_request.last_sequence_number == 1


def test_execute_command_stops_reconnecting_after_the_retry_budget(monkeypatch):
    monkeypatch.setattr(sandbox_mod, "_DEFAULT_MAX_ATTEMPTS", 2)
    captured = _install_stub(
        monkeypatch,
        execute=[_start(), _RpcError(grpc.StatusCode.UNAVAILABLE)],
        attach=[_attach_response(2, data=pb.DataEvent(stdout=b"x")), _RpcError(grpc.StatusCode.UNAVAILABLE)],
    )

    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    with pytest.raises(grpc.RpcError) as error:
        process.wait(timeout=5)
    assert error.value.code() == grpc.StatusCode.UNAVAILABLE
    assert len(captured["attach_requests"]) == 2


def test_execute_command_fails_when_the_stream_ends_without_an_end_event(monkeypatch):
    _install_stub(monkeypatch, execute=[_start(), _response(2, data=pb.DataEvent(stdout=b"x"))])

    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    with pytest.raises(RuntimeError, match="ended before the command exited"):
        process.wait(timeout=5)
    assert process.exit_code is None


def test_execute_command_surfaces_a_non_retryable_stream_failure(monkeypatch):
    _install_stub(
        monkeypatch,
        execute=[
            _start(),
            _response(2, data=pb.DataEvent(stdout=b"partial")),
            _RpcError(grpc.StatusCode.PERMISSION_DENIED),
        ],
    )

    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    with pytest.raises(grpc.RpcError):
        process.wait()
    with pytest.raises(grpc.RpcError):
        list(process.stdout)
    assert process.exit_code is None


def test_wait_raises_timeout_while_the_command_runs(monkeypatch):
    release = threading.Event()
    _install_stub(monkeypatch, execute=[_start(), release.wait, _response(2, end=pb.EndEvent(exit_code=0))])

    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    with pytest.raises(TimeoutError):
        process.wait(timeout=0.05)
    release.set()
    assert process.wait() == 0


def test_connect_command_replays_output_from_the_beginning(monkeypatch):
    captured = _install_stub(
        monkeypatch,
        attach=[
            _attach_response(1, start=pb.StartEvent(pid=9, command_id="cmd-1")),
            _attach_response(2, data=pb.DataEvent(stdout=b"replayed")),
            _attach_response(3, end=pb.EndEvent(exit_code=4)),
        ],
    )

    process = SandboxExt(_FakeApiClient()).connect_command("sandboxes/s1", "cmd-1")

    assert process.stdout.read() == "replayed"
    assert process.wait() == 4
    assert process.pid == 9
    [attach_request] = captured["attach_requests"]
    assert attach_request.command_id == "cmd-1"
    assert attach_request.last_sequence_number == 0


def test_close_tears_down_a_blocked_command(monkeypatch):
    cancelled = threading.Event()
    captured = _install_stub(
        monkeypatch,
        execute=[_start(), cancelled.wait, _RpcError(grpc.StatusCode.CANCELLED)],
        on_channel_close=cancelled.set,
    )
    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    reader_done = threading.Event()
    output = []

    def read():
        output.append(process.stdout.read())
        reader_done.set()

    threading.Thread(target=read, daemon=True).start()
    assert not reader_done.wait(0.3)  # hung: no output and the stream is blocked

    process.close()

    assert reader_done.wait(5)
    assert output == [""]
    assert process._closed
    assert captured["channels"][0].closed >= 1
    with pytest.raises(RuntimeError, match="handle was closed"):
        process.wait(timeout=5)


def test_close_is_idempotent_after_completion(monkeypatch):
    _install_stub(monkeypatch, execute=[_start(), _response(2, end=pb.EndEvent(exit_code=0))])
    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    assert process.wait(timeout=5) == 0
    process.close()
    process.close()
    assert process._closed


def test_context_manager_closes_the_handle(monkeypatch):
    cancelled = threading.Event()
    _install_stub(
        monkeypatch,
        execute=[_start(), cancelled.wait, _RpcError(grpc.StatusCode.CANCELLED)],
        on_channel_close=cancelled.set,
    )

    with SandboxExt(_FakeApiClient()).execute_command("s", "cmd") as process:
        assert process.command_id == "cmd-1"

    assert process._closed
    assert process._done.is_set()


def test_read_times_out_when_output_stalls(monkeypatch):
    stall = threading.Event()
    _install_stub(monkeypatch, execute=[_start(), stall.wait, _response(2, end=pb.EndEvent(exit_code=0))])
    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    with pytest.raises(TimeoutError):
        process.stdout.read(timeout=0.3)

    stall.set()
    assert process.wait(timeout=5) == 0


def test_output_iterates_lines_across_chunk_boundaries(monkeypatch):
    _install_stub(
        monkeypatch,
        execute=[
            _start(),
            _response(2, data=pb.DataEvent(stdout=b"foo")),
            _response(3, data=pb.DataEvent(stdout=b"bar\nbaz\n")),
            _response(4, data=pb.DataEvent(stdout=b"qux")),
            _response(5, end=pb.EndEvent(exit_code=0)),
        ],
    )
    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    assert list(process.stdout) == ["foobar\n", "baz\n", "qux"]
    assert process.wait() == 0


def test_readline_returns_one_line_at_a_time(monkeypatch):
    _install_stub(
        monkeypatch,
        execute=[
            _start(),
            _response(2, data=pb.DataEvent(stdout=b"one\ntwo\n")),
            _response(3, end=pb.EndEvent(exit_code=0)),
        ],
    )
    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    assert process.stdout.readline() == "one\n"
    assert process.stdout.readline() == "two\n"
    assert process.stdout.readline() == ""  # EOF
    assert process.wait() == 0


def test_read1_returns_output_as_it_arrives(monkeypatch):
    _install_stub(
        monkeypatch,
        execute=[
            _start(),
            _response(2, data=pb.DataEvent(stdout=b"ab")),
            _response(3, data=pb.DataEvent(stdout=b"cd")),
            _response(4, end=pb.EndEvent(exit_code=0)),
        ],
    )
    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    out = process.stdout
    chunks = []
    while chunk := out.read1():
        chunks.append(chunk)
    assert chunks == ["ab", "cd"]
    assert out.read1() == ""  # EOF
    assert process.wait() == 0


def test_read_with_size_returns_bounded_output(monkeypatch):
    _install_stub(
        monkeypatch,
        execute=[
            _start(),
            _response(2, data=pb.DataEvent(stdout=b"ab")),
            _response(3, data=pb.DataEvent(stdout=b"cd")),
            _response(4, data=pb.DataEvent(stdout=b"ef")),
            _response(5, end=pb.EndEvent(exit_code=0)),
        ],
    )
    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    out = process.stdout
    assert out.read(3) == "abc"  # exactly size units; remainder stays buffered
    assert out.read(10) == "def"  # size larger than what is left returns the rest
    assert out.read() == ""  # drained
    assert process.wait() == 0


def test_read1_with_size_returns_at_most_size(monkeypatch):
    _install_stub(
        monkeypatch,
        execute=[
            _start(),
            _response(2, data=pb.DataEvent(stdout=b"abcd")),
            _response(3, end=pb.EndEvent(exit_code=0)),
        ],
    )
    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    out = process.stdout
    assert out.read1(2) == "ab"  # at most size from what is available now
    assert out.read1(2) == "cd"  # remainder stayed buffered
    assert out.read1() == ""  # EOF
    assert process.wait() == 0


def test_pid_is_available_synchronously(monkeypatch):
    release = threading.Event()
    _install_stub(monkeypatch, execute=[_start(pid=4321), release.wait, _response(2, end=pb.EndEvent(exit_code=0))])

    process = SandboxExt(_FakeApiClient()).execute_command("s", "cmd")

    # Set from the start event before execute_command returns - the command is
    # still running (reader blocked) and no output has been read.
    assert process.pid == 4321
    release.set()
    assert process.wait() == 0


# The fake workspace stands in for the sandbox proxy: it records each request head
# that the relay sends, so these tests check exactly what leaves the SDK.

_WAIT_SECONDS = 5
_SANDBOX_ID = "happy-panda-4821"
_PROXY_PREFIX = f"/sandbox-proxy/sandboxes/{_SANDBOX_ID}/ports/10080"


@credentials_strategy("sandbox-forward-test-bearer", [])
def _bearer_credentials(_cfg):
    return lambda: {"Authorization": "Bearer dapi-token"}


class _FakeWorkspace(socketserver.ThreadingTCPServer):
    """Records each request head and either echoes an upgraded stream or answers with a fixed response."""

    daemon_threads = True
    allow_reuse_address = True

    def __init__(self):
        self.received = queue.Queue()
        # When set, an upgraded stream is echoed until its peer closes it, and
        # ``upgrade_closed`` is set once this side has seen that close.
        self.echo_until_closed = False
        self.upgrade_closed = threading.Event()
        super().__init__(("127.0.0.1", 0), _FakeWorkspaceHandler)

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.server_address[1]}"


_WORKSPACE_RESPONSE = (
    b"HTTP/1.1 201 Created\r\nSet-Cookie: app=1\r\nContent-Length: 5\r\nConnection: close\r\n\r\nhello"
)
_CROSS_SITE_REFUSAL = sandbox_mod._error_response(403, "Forbidden", "requests must come from the forward's own URL")


class _FakeWorkspaceHandler(socketserver.StreamRequestHandler):
    server: _FakeWorkspace

    def handle(self):
        request_line = self.rfile.readline().decode("latin-1").rstrip("\r\n")
        if request_line.startswith("GET /.well-known/databricks-config "):
            # WorkspaceClient probes host metadata at construction; that is not a relayed request.
            self.wfile.write(b"HTTP/1.1 404 Not Found\r\nContent-Length: 0\r\nConnection: close\r\n\r\n")
            return
        headers = {}
        while line := self.rfile.readline().decode("latin-1").rstrip("\r\n"):
            name, _, value = line.partition(":")
            headers[name.strip().lower()] = value.strip()
        body = self.rfile.read(int(headers.get("content-length", "0")))
        self.server.received.put((request_line, headers, body))
        if headers.get("upgrade") == "websocket":
            self.wfile.write(b"HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: upgrade\r\n\r\n")
            self.wfile.flush()
            if self.server.echo_until_closed:
                try:
                    while chunk := self.rfile.read1(4096):
                        self.wfile.write(chunk)
                        self.wfile.flush()
                except OSError:
                    pass  # a reset is a close too
                self.server.upgrade_closed.set()
                return
            self.wfile.write(self.rfile.read(4))
            return
        self.wfile.write(_WORKSPACE_RESPONSE)


@pytest.fixture
def workspace():
    server = _FakeWorkspace()
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield server
    server.shutdown()
    server.server_close()


@pytest.fixture
def forward(workspace):
    with Forward(
        host=workspace.url,
        authenticate=lambda: {"Authorization": "Bearer dapi-token"},
        name=_SANDBOX_ID,
        remote_port=10080,
    ) as forward:
        yield forward


def _connect(port: int) -> socket.socket:
    return socket.create_connection(("127.0.0.1", port), timeout=_WAIT_SECONDS)


def _host(forward: Forward) -> bytes:
    return f"Host: 127.0.0.1:{forward.local_port}".encode()


@pytest.mark.parametrize("name", [f"sandboxes/{_SANDBOX_ID}", _SANDBOX_ID])
def test_sandbox_forward_targets_the_sandbox_proxy_with_sdk_credentials(workspace, name):
    client = WorkspaceClient(host=workspace.url, credentials_strategy=_bearer_credentials)

    with client.sandbox.forward(name, 10080) as forward:
        connection = http.client.HTTPConnection("127.0.0.1", forward.local_port, timeout=_WAIT_SECONDS)
        connection.request("GET", "/hello", headers={"Authorization": "Basic local-credential"})
        connection.getresponse().read()

    request_line, headers, _ = workspace.received.get(timeout=_WAIT_SECONDS)
    assert request_line == f"GET {_PROXY_PREFIX}/hello HTTP/1.1"
    assert headers["authorization"] == "Bearer dapi-token"


def test_relays_requests_with_the_token_and_the_apps_path(forward, workspace):
    connection = http.client.HTTPConnection("127.0.0.1", forward.local_port, timeout=_WAIT_SECONDS)
    connection.request(
        "POST",
        "/api/items?limit=5",
        body=b"payload",
        headers={"Authorization": "Basic local-credential", "Cookie": "app=1"},
    )
    response = connection.getresponse()

    request_line, headers, body = workspace.received.get(timeout=_WAIT_SECONDS)
    assert request_line == f"POST {_PROXY_PREFIX}/api/items?limit=5 HTTP/1.1"
    assert headers["authorization"] == "Bearer dapi-token"
    assert headers["host"] == f"127.0.0.1:{workspace.server_address[1]}"
    assert headers["cookie"] == "app=1"
    assert body == b"payload"
    assert response.status == 201
    assert response.getheader("Set-Cookie") == "app=1"
    assert response.read() == b"hello"


def test_relays_upgraded_connections_in_both_directions(forward, workspace):
    with _connect(forward.local_port) as client:
        client.sendall(
            b"GET /ws HTTP/1.1\r\n" + _host(forward) + b"\r\nConnection: Upgrade\r\nUpgrade: websocket\r\n\r\n"
        )
        reader = client.makefile("rb")
        assert reader.readline().startswith(b"HTTP/1.1 101")
        while reader.readline() != b"\r\n":
            pass
        request_line, headers, _ = workspace.received.get(timeout=_WAIT_SECONDS)
        assert request_line == f"GET {_PROXY_PREFIX}/ws HTTP/1.1"
        assert headers["connection"] == "upgrade"

        client.sendall(b"ping")
        assert reader.read(4) == b"ping"


def _open_websocket_session(local_port: int):
    """Upgrade a local connection through the forward and return it with its reader."""
    client = _connect(local_port)
    # The relay only serves the loopback authority it listens on, with its port.
    client.sendall(
        f"GET /ws HTTP/1.1\r\nHost: 127.0.0.1:{local_port}\r\nConnection: Upgrade\r\nUpgrade: websocket\r\n\r\n".encode()
    )
    reader = client.makefile("rb")
    assert reader.readline().startswith(b"HTTP/1.1 101")
    while reader.readline() != b"\r\n":
        pass
    return client, reader


def test_sandbox_forward_carries_a_websocket_session_until_the_forward_closes(workspace):
    workspace.echo_until_closed = True
    client = WorkspaceClient(host=workspace.url, credentials_strategy=_bearer_credentials)
    forward = client.sandbox.forward(f"sandboxes/{_SANDBOX_ID}", 10080)
    session, reader = _open_websocket_session(forward.local_port)
    try:
        request_line, headers, _ = workspace.received.get(timeout=_WAIT_SECONDS)
        assert request_line == f"GET {_PROXY_PREFIX}/ws HTTP/1.1"
        assert headers["authorization"] == "Bearer dapi-token"

        for message in (b"first", b"second message"):
            session.sendall(message)
            assert reader.read(len(message)) == message

        forward.close()

        # Both ends of the session see it end: the local client and the app.
        assert reader.read() == b""
        assert workspace.upgrade_closed.wait(_WAIT_SECONDS)
    finally:
        session.close()
        forward.close()


def test_forwarded_websocket_session_releases_the_app_when_the_client_closes(forward, workspace):
    workspace.echo_until_closed = True
    session, reader = _open_websocket_session(forward.local_port)
    session.sendall(b"ping")
    assert reader.read(4) == b"ping"

    reader.close()
    session.close()

    assert workspace.upgrade_closed.wait(_WAIT_SECONDS)


def test_forwarded_websocket_session_ends_when_the_app_closes(forward, workspace):
    # The fake app echoes four bytes and then closes its side of the session.
    session, reader = _open_websocket_session(forward.local_port)
    with session:
        session.sendall(b"ping")
        assert reader.read(4) == b"ping"
        assert reader.read() == b""

    # The forward keeps serving new connections afterwards.
    connection = http.client.HTTPConnection("127.0.0.1", forward.local_port, timeout=_WAIT_SECONDS)
    connection.request("GET", "/after")
    assert connection.getresponse().status == 201


def test_answers_after_the_client_half_closes(forward):
    with _connect(forward.local_port) as client:
        client.sendall(b"GET /half HTTP/1.1\r\n" + _host(forward) + b"\r\n\r\n")
        client.shutdown(socket.SHUT_WR)

        response = client.makefile("rb").read()

    assert response.startswith(b"HTTP/1.1 201 Created"), response
    assert response.endswith(b"hello"), response


@pytest.mark.parametrize(
    "head",
    [
        b"GARBAGE\r\n\r\n",
        b"GET /../../api/2.0/clusters/list HTTP/1.1\r\nHost: x\r\n\r\n",
        b"GET /..;/..;/..;/..;/..;/api/2.0/preview/scim/v2/Me HTTP/1.1\r\nHost: x\r\n\r\n",
        b"POST /x HTTP/1.1\r\nHost: x\r\nContent-Length: 3\r\nTransfer-Encoding: chunked\r\n\r\n",
        b"POST /x HTTP/1.1\r\nHost: x\r\nContent-Length: 3\r\nContent-Length: 4\r\n\r\n",
        b"POST /x HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: gzip, chunked\r\n\r\n",
        b"POST /x HTTP/1.1\r\nHost: x\r\nContent-Length: +3\r\n\r\n",
    ],
)
def test_answers_400_without_reaching_the_workspace(forward, workspace, head):
    with _connect(forward.local_port) as client:
        client.sendall(head)
        response = client.makefile("rb").read()

    assert response.startswith(b"HTTP/1.1 400 Bad Request"), response
    assert workspace.received.empty()


@pytest.mark.parametrize(
    "host, extra",
    [
        (b"Host: other.example", b""),
        (b"Host: 127.0.0.1:1", b""),
        (None, b"\r\nOrigin: https://other.example"),
        (None, b"\r\nOrigin: null"),
        (None, b"\r\nOrigin: https://localhost:5173\r\nSec-Fetch-Site: cross-site\r\nSec-Fetch-Mode: cors"),
        (None, b"\r\nSec-Fetch-Site: cross-site\r\nSec-Fetch-Mode: cors\r\nSec-Fetch-Dest: empty"),
        (None, b"\r\nSec-Fetch-Site: cross-site\r\nSec-Fetch-Mode: navigate\r\nSec-Fetch-Dest: iframe"),
        # Only the first of a repeated header would be checked, so repeats are refused.
        (None, b"\r\nHost: other.example"),
        (None, b"\r\nSec-Fetch-Site: same-origin\r\nSec-Fetch-Site: cross-site\r\nSec-Fetch-Mode: cors"),
        (
            None,
            b"\r\nSec-Fetch-Site: cross-site\r\nSec-Fetch-Mode: navigate\r\nSec-Fetch-Mode: cors"
            b"\r\nSec-Fetch-Dest: document",
        ),
        (
            None,
            b"\r\nSec-Fetch-Site: cross-site\r\nSec-Fetch-Mode: navigate\r\nSec-Fetch-Dest: document"
            b"\r\nSec-Fetch-Dest: empty",
        ),
    ],
)
def test_answers_403_to_requests_for_pages_on_other_sites(forward, workspace, host, extra):
    with _connect(forward.local_port) as client:
        client.sendall(b"GET /page HTTP/1.1\r\n" + (host or _host(forward)) + extra + b"\r\n\r\n")
        response = client.makefile("rb").read()

    assert response == _CROSS_SITE_REFUSAL, response
    assert workspace.received.empty()


@pytest.mark.parametrize("method", [b"POST", b"PUT", b"DELETE"])
def test_answers_403_to_navigations_from_other_sites_that_are_not_page_loads(forward, workspace, method):
    # A cross-site form POST is sent as a document navigation, so only the method separates it
    # from a link click.
    with _connect(forward.local_port) as client:
        client.sendall(
            method
            + b" /form HTTP/1.1\r\n"
            + _host(forward)
            + b"\r\nSec-Fetch-Site: cross-site\r\nSec-Fetch-Mode: navigate\r\nSec-Fetch-Dest: document"
            + b"\r\nContent-Length: 0\r\n\r\n"
        )
        response = client.makefile("rb").read()

    assert response == _CROSS_SITE_REFUSAL, response
    assert workspace.received.empty()


# Fake /proc/net tables let these tests pick who owns the client's socket, which a test
# process can't change for a real one, and run the Linux check on every platform.
_PROC_NET_HEADER = "  sl  local_address rem_address   st tx_queue rx_queue tr tm->when retrnsmt   uid  timeout inode"
_OTHER_USER_REFUSAL = sandbox_mod._error_response(
    403, "Forbidden", "the forward serves only the OS user that opened it"
)
_RELAY_UID = 1000
_OTHER_UID = 1001


def _proc_net_row(local: str, remote: str, uid: int, inode: int = 4242) -> str:
    return f"   0: {local} {remote} 01 00000000:00000000 00:00000000 00000000 {uid:>5}        0 {inode} 1"


def _write_proc_net(directory, tcp=None, tcp6=None) -> None:
    for name, rows in (("tcp", tcp), ("tcp6", tcp6)):
        if rows is not None:
            (directory / name).write_text("\n".join([_PROC_NET_HEADER, *rows]) + "\n")


def _proc_net_v4(address) -> str:
    host, port = address[:2]
    return f"{int.from_bytes(socket.inet_aton(host), sys.byteorder):08X}:{port:04X}"


@pytest.fixture
def counted_forward(workspace):
    """A forward and the number of times it has fetched credentials."""
    authentications = []

    def authenticate():
        authentications.append(None)
        return {"Authorization": "Bearer dapi-token"}

    with Forward(host=workspace.url, authenticate=authenticate, name=_SANDBOX_ID, remote_port=10080) as forward:
        yield forward, authentications


@pytest.fixture
def linux_relay_user(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setattr(os, "geteuid", lambda: _RELAY_UID, raising=False)
    monkeypatch.setattr(sandbox_mod, "_PROC_NET_DIR", str(tmp_path))
    return tmp_path


# 127.0.0.1:8080 is the relay and 127.0.0.1:54321 the client, in the byte order of a little-endian host.
_RELAY_V4 = "0100007F:1F90"
_CLIENT_V4 = "0100007F:D431"
_RELAY_MAPPED = "0000000000000000FFFF00000100007F:1F90"
_CLIENT_MAPPED = "0000000000000000FFFF00000100007F:D431"


@pytest.mark.skipif(sys.byteorder != "little", reason="the rows are written in little-endian byte order")
@pytest.mark.parametrize(
    "tcp, tcp6, want",
    [
        ([_proc_net_row(_CLIENT_V4, _RELAY_V4, 1001)], [], 1001),
        # A client on an IPv6 socket is listed in tcp6 with IPv4-mapped addresses.
        ([], [_proc_net_row(_CLIENT_MAPPED, _RELAY_MAPPED, 1001)], 1001),
        # A kernel without IPv6 has no tcp6 table.
        ([_proc_net_row(_CLIENT_V4, _RELAY_V4, 1001)], None, 1001),
        # The relay's own end of the connection, and the client's address on another connection, aren't the client.
        (
            [
                _proc_net_row(_RELAY_V4, _CLIENT_V4, 1000),
                _proc_net_row(_CLIENT_V4, "0100007F:0050", 1000),
                _proc_net_row(_CLIENT_V4, _RELAY_V4, 1001),
            ],
            [],
            1001,
        ),
        # The client's socket is gone.
        ([_proc_net_row(_RELAY_V4, _CLIENT_V4, 1000)], [], None),
        # Timewait sockets are listed with inode 0 and uid 0.
        ([_proc_net_row(_CLIENT_V4, _RELAY_V4, 0, inode=0)], [], None),
        # Timewait rows are refused wherever they are listed.
        ([_proc_net_row(_CLIENT_V4, _RELAY_V4, 1001), _proc_net_row(_CLIENT_V4, _RELAY_V4, 0, inode=0)], [], None),
        ([_proc_net_row(_CLIENT_V4, _RELAY_V4, 1001)], [_proc_net_row(_CLIENT_MAPPED, _RELAY_MAPPED, 1002)], None),
        (None, None, None),
        # An unreadable table.
        ("directory", [_proc_net_row(_CLIENT_MAPPED, _RELAY_MAPPED, 1001)], None),
    ],
)
def test_client_uid_is_the_owner_of_the_clients_socket(tmp_path, monkeypatch, tcp, tcp6, want):
    monkeypatch.setattr(sandbox_mod, "_PROC_NET_DIR", str(tmp_path))
    if tcp == "directory":
        (tmp_path / "tcp").mkdir()
        tcp = None
    _write_proc_net(tmp_path, tcp, tcp6)

    assert _client_uid(("127.0.0.1", 8080), ("127.0.0.1", 54321)) == want


@pytest.mark.parametrize(
    "owner, want, forwarded",
    [
        pytest.param(_RELAY_UID, _WORKSPACE_RESPONSE, True, id="same-user"),
        pytest.param(_OTHER_UID, _OTHER_USER_REFUSAL, False, id="other-user"),
        pytest.param(None, _OTHER_USER_REFUSAL, False, id="no-row-for-the-client"),
    ],
)
def test_serves_only_the_os_user_that_opened_the_forward(
    counted_forward, workspace, linux_relay_user, owner, want, forwarded
):
    forward, authentications = counted_forward
    with socket.socket() as client:
        # Bound first, so the table lists the connection before the relay checks it at accept.
        client.bind(("127.0.0.1", 0))
        relay = ("127.0.0.1", forward.local_port)
        rows = [_proc_net_row(_proc_net_v4(relay), _proc_net_v4(client.getsockname()), _RELAY_UID)]
        if owner is not None:
            rows.append(_proc_net_row(_proc_net_v4(client.getsockname()), _proc_net_v4(relay), owner))
        _write_proc_net(linux_relay_user, tcp=rows, tcp6=[])
        client.settimeout(_WAIT_SECONDS)
        client.connect(relay)
        client.sendall(b"GET /page HTTP/1.1\r\n" + _host(forward) + b"\r\n\r\n")
        response = client.makefile("rb").read()

    assert response == want, response
    assert (workspace.received.empty(), len(authentications)) == (not forwarded, int(forwarded))


def test_refuses_every_connection_when_proc_net_is_missing(counted_forward, workspace, linux_relay_user):
    forward, authentications = counted_forward
    linux_relay_user.rmdir()

    with _connect(forward.local_port) as client:
        client.sendall(b"GET /page HTTP/1.1\r\n" + _host(forward) + b"\r\n\r\n")
        response = client.makefile("rb").read()

    assert response == _OTHER_USER_REFUSAL, response
    assert (workspace.received.empty(), authentications) == (True, [])


@pytest.mark.parametrize("platform", ["darwin", "win32"])
def test_does_not_check_the_os_user_outside_linux(forward, monkeypatch, tmp_path, platform):
    monkeypatch.setattr(sys, "platform", platform)
    monkeypatch.setattr(sandbox_mod, "_PROC_NET_DIR", str(tmp_path / "missing"))

    with _connect(forward.local_port) as client:
        client.sendall(b"GET /page HTTP/1.1\r\n" + _host(forward) + b"\r\n\r\n")
        response = client.makefile("rb").read()

    assert response == _WORKSPACE_RESPONSE, response


@pytest.mark.skipif(sys.platform != "linux", reason="reads the kernel's /proc/net/tcp6")
def test_serves_its_own_user_over_an_ipv6_socket(forward):
    try:
        client = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
    except OSError:
        pytest.skip("IPv6 is disabled")
    with client:
        client.settimeout(_WAIT_SECONDS)
        client.connect(("::ffff:127.0.0.1", forward.local_port))
        client.sendall(b"GET /page HTTP/1.1\r\n" + _host(forward) + b"\r\n\r\n")
        response = client.makefile("rb").read()

    assert response == _WORKSPACE_RESPONSE, response


@pytest.mark.parametrize(
    "host, extra",
    [
        (None, b"\r\nSec-Fetch-Site: cross-site\r\nSec-Fetch-Mode: navigate\r\nSec-Fetch-Dest: document"),
        # Browsers treat localhost and 127.0.0.1 as different sites.
        (None, b"\r\nOrigin: http://localhost:5173\r\nSec-Fetch-Site: cross-site\r\nSec-Fetch-Mode: cors"),
        (None, b"\r\nSec-Fetch-Site: none\r\nSec-Fetch-Mode: navigate\r\nSec-Fetch-Dest: document"),
        ("localhost", b""),
        ("localhost", b"\r\nOrigin: http://localhost:5173\r\nSec-Fetch-Site: same-site\r\nSec-Fetch-Mode: cors"),
    ],
)
def test_relays_page_loads_and_requests_from_local_pages(forward, workspace, host, extra):
    host_line = f"Host: localhost:{forward.local_port}".encode() if host else _host(forward)
    with _connect(forward.local_port) as client:
        client.sendall(b"GET /page HTTP/1.1\r\n" + host_line + extra + b"\r\n\r\n")
        response = client.makefile("rb").read()

    assert response == _WORKSPACE_RESPONSE, response


def test_refuses_requests_without_fetching_credentials(workspace):
    calls = []

    def authenticate():
        calls.append(None)
        return {"Authorization": "Bearer t"}

    with Forward(host=workspace.url, authenticate=authenticate, name=_SANDBOX_ID, remote_port=10080) as forward:
        for head in (b"GET /..;/x HTTP/1.1\r\n" + _host(forward), b"GET /x HTTP/1.1\r\nHost: other.example"):
            with _connect(forward.local_port) as client:
                client.sendall(head + b"\r\n\r\n")
                client.makefile("rb").read()

    assert calls == []
    assert workspace.received.empty()


def test_holds_bytes_after_an_upgrade_request_until_the_workspace_switches_protocols():
    sent_after_head = queue.Queue()

    def decline_upgrade(listener: socket.socket) -> None:
        connection, _ = listener.accept()
        with connection:
            data = b""
            while b"\r\n\r\n" not in data:
                data += connection.recv(65536)
            extra = data.partition(b"\r\n\r\n")[2]
            connection.sendall(b"HTTP/1.1 400 Bad Request\r\nContent-Length: 0\r\n\r\n")
            connection.settimeout(0.5)
            try:
                extra += connection.recv(65536)
            except socket.timeout:
                pass
            sent_after_head.put(extra)

    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        threading.Thread(target=decline_upgrade, args=(listener,), daemon=True).start()
        with Forward(
            host=f"http://127.0.0.1:{listener.getsockname()[1]}",
            authenticate=lambda: {"Authorization": "Bearer t"},
            name=_SANDBOX_ID,
            remote_port=10080,
        ) as forward:
            with _connect(forward.local_port) as client:
                client.sendall(
                    b"GET /ws HTTP/1.1\r\n" + _host(forward) + b"\r\nConnection: Upgrade\r\nUpgrade: websocket\r\n\r\n"
                    b"GET /next HTTP/1.1\r\n\r\n"
                )

                assert client.makefile("rb").readline().startswith(b"HTTP/1.1 400")
                assert sent_after_head.get(timeout=_WAIT_SECONDS) == b""


def _serve_each_connection(listener: socket.socket, handle) -> None:
    """Accepts connections on ``listener`` until it closes, handling each on its own thread."""
    while True:
        try:
            connection, _ = listener.accept()
        except OSError:
            return
        threading.Thread(target=handle, args=(connection,), daemon=True).start()


def _read_request_head(connection: socket.socket) -> bytes:
    data = b""
    while b"\r\n\r\n" not in data:
        chunk = connection.recv(65536)
        if not chunk:
            break
        data += chunk
    return data


def test_frees_the_connection_after_a_declined_upgrade_the_workspace_keeps_open(monkeypatch):
    monkeypatch.setattr(sandbox_mod, "_MAX_CONNECTIONS", 1)
    done = threading.Event()
    declined = b"HTTP/1.1 400 Bad Request\r\nContent-Length: 4\r\n\r\nnope"

    def workspace(connection: socket.socket) -> None:
        with connection:
            if b"Upgrade: websocket" in _read_request_head(connection):
                # Keeps the connection open after declining, as the gateway does.
                connection.sendall(declined)
                done.wait(_WAIT_SECONDS)
            else:
                connection.sendall(_WORKSPACE_RESPONSE)

    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        threading.Thread(target=_serve_each_connection, args=(listener, workspace), daemon=True).start()
        try:
            with Forward(
                host=f"http://127.0.0.1:{listener.getsockname()[1]}",
                authenticate=lambda: {"Authorization": "Bearer t"},
                name=_SANDBOX_ID,
                remote_port=10080,
            ) as forward:
                with _connect(forward.local_port) as client:
                    client.sendall(
                        b"GET /ws HTTP/1.1\r\n"
                        + _host(forward)
                        + b"\r\nConnection: Upgrade\r\nUpgrade: websocket\r\n\r\n"
                        b"GET /next HTTP/1.1\r\n" + _host(forward) + b"\r\n\r\n"
                    )
                    # The relay closes once the response is complete, so the pipelined request
                    # fails visibly instead of waiting on a connection nothing reads.
                    assert client.makefile("rb").read() == declined

                next_request = b"GET /next HTTP/1.1\r\n" + _host(forward) + b"\r\n\r\n"
                assert _send_once_a_slot_is_free(forward, next_request) == _WORKSPACE_RESPONSE
        finally:
            done.set()


def _send_once_a_slot_is_free(forward: Forward, request: bytes) -> bytes:
    """Sends ``request`` on a new connection and returns the response, retrying while the relay
    answers 503: a handler returns its slot just after it closes its connections."""
    deadline = time.monotonic() + _WAIT_SECONDS
    while True:
        with _connect(forward.local_port) as client:
            client.sendall(request)
            response = client.makefile("rb").read()
        if not response.startswith(b"HTTP/1.1 503") or time.monotonic() > deadline:
            return response
        time.sleep(0.05)


@contextlib.contextmanager
def _forward_to(workspace):
    """A forward to a workspace that runs ``workspace`` on each connection it accepts."""
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        threading.Thread(target=_serve_each_connection, args=(listener, workspace), daemon=True).start()
        with Forward(
            host=f"http://127.0.0.1:{listener.getsockname()[1]}",
            authenticate=lambda: {"Authorization": "Bearer t"},
            name=_SANDBOX_ID,
            remote_port=10080,
        ) as forward:
            yield forward


_SWITCHED = b"HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: upgrade\r\n\r\n"


def _websocket_upgrade(forward: Forward) -> bytes:
    return b"GET /ws HTTP/1.1\r\n" + _host(forward) + b"\r\nConnection: Upgrade\r\nUpgrade: websocket\r\n\r\n"


def _read_exactly(connection: socket.socket, size: int) -> bytes:
    data = b""
    while len(data) < size and (chunk := connection.recv(size - len(data))):
        data += chunk
    return data


def test_waits_for_an_upgrade_answer_slower_than_the_head_timeout(monkeypatch):
    monkeypatch.setattr(sandbox_mod, "_HEAD_TIMEOUT_SECONDS", 0.2)

    def workspace(connection: socket.socket) -> None:
        with connection:
            _read_request_head(connection)
            # The gateway may first have to start a stopped sandbox.
            time.sleep(0.5)
            connection.sendall(_SWITCHED)
            connection.sendall(_read_exactly(connection, 4))

    with _forward_to(workspace) as forward, _connect(forward.local_port) as client:
        client.sendall(_websocket_upgrade(forward))
        assert _read_exactly(client, len(_SWITCHED)) == _SWITCHED
        client.sendall(b"ping")
        assert _read_exactly(client, 4) == b"ping"


def test_answers_502_when_the_workspace_closes_an_upgrade_without_answering():
    def workspace(connection: socket.socket) -> None:
        with connection:
            _read_request_head(connection)

    with _forward_to(workspace) as forward, _connect(forward.local_port) as client:
        client.sendall(_websocket_upgrade(forward))
        time.sleep(0.3)
        # Sent after the relay has answered, before the client reads the answer.
        client.sendall(b"x" * 100)
        time.sleep(0.3)
        response = client.makefile("rb").read()
        assert response.startswith(b"HTTP/1.1 502 Bad Gateway")
        assert response.endswith(b"no valid response from the workspace\n")
        assert client.getsockopt(socket.SOL_SOCKET, socket.SO_ERROR) == 0


def test_frees_the_connection_when_the_client_leaves_before_the_upgrade_answer(monkeypatch):
    monkeypatch.setattr(sandbox_mod, "_MAX_CONNECTIONS", 1)
    upgrade_received = threading.Event()
    workspace_saw_close = queue.Queue()

    def workspace(connection: socket.socket) -> None:
        with connection:
            if b"Upgrade: websocket" not in _read_request_head(connection):
                connection.sendall(_WORKSPACE_RESPONSE)
                return
            upgrade_received.set()
            # Like a gateway still starting a stopped sandbox: never answers.
            connection.settimeout(_WAIT_SECONDS)
            try:
                workspace_saw_close.put(connection.recv(1) == b"")
            except socket.timeout:
                workspace_saw_close.put(False)

    with _forward_to(workspace) as forward:
        with _connect(forward.local_port) as abandoned:
            abandoned.sendall(_websocket_upgrade(forward))
            assert upgrade_received.wait(_WAIT_SECONDS)
        assert workspace_saw_close.get(timeout=2 * _WAIT_SECONDS)

        next_request = b"GET /next HTTP/1.1\r\n" + _host(forward) + b"\r\n\r\n"
        assert _send_once_a_slot_is_free(forward, next_request) == _WORKSPACE_RESPONSE


def test_forwards_bytes_sent_before_the_answer_up_to_the_held_limit_after_switching_protocols():
    early = bytes(range(256)) * (sandbox_mod._MAX_HELD_UPGRADE_BYTES // 256)
    received = queue.Queue()

    def workspace(connection: socket.socket) -> None:
        with connection:
            _read_request_head(connection)
            time.sleep(0.3)
            connection.sendall(_SWITCHED)
            received.put(_read_exactly(connection, len(early)))

    with _forward_to(workspace) as forward, _connect(forward.local_port) as client:
        client.sendall(_websocket_upgrade(forward) + early)
        assert _read_exactly(client, len(_SWITCHED)) == _SWITCHED
        assert received.get(timeout=_WAIT_SECONDS) == early


def test_ends_an_upgrade_whose_client_sends_past_the_held_limit_before_the_answer(monkeypatch):
    monkeypatch.setattr(sandbox_mod, "_MAX_CONNECTIONS", 1)
    workspace_saw_close = queue.Queue()

    def workspace(connection: socket.socket) -> None:
        with connection:
            if b"Upgrade: websocket" not in _read_request_head(connection):
                connection.sendall(_WORKSPACE_RESPONSE)
                return
            # Never answers, so only the relay can end the exchange.
            connection.settimeout(_WAIT_SECONDS)
            try:
                workspace_saw_close.put(connection.recv(65536) == b"")
            except socket.timeout:
                workspace_saw_close.put(False)

    with _forward_to(workspace) as forward:
        with _connect(forward.local_port) as client:
            client.sendall(_websocket_upgrade(forward))
            # Sent while the workspace hasn't answered; stays open, so only the limit can end it.
            client.sendall(b"x" * (sandbox_mod._MAX_HELD_UPGRADE_BYTES + 1))
            assert workspace_saw_close.get(timeout=2 * _WAIT_SECONDS)

        next_request = b"GET /next HTTP/1.1\r\n" + _host(forward) + b"\r\n\r\n"
        assert _send_once_a_slot_is_free(forward, next_request) == _WORKSPACE_RESPONSE


def test_relays_informational_responses_before_switching_protocols():
    early_hints = b"HTTP/1.1 103 Early Hints\r\nLink: </app.css>; rel=preload\r\n\r\n"

    def workspace(connection: socket.socket) -> None:
        with connection:
            _read_request_head(connection)
            connection.sendall(early_hints + _SWITCHED)
            connection.sendall(_read_exactly(connection, 4))

    with _forward_to(workspace) as forward, _connect(forward.local_port) as client:
        client.sendall(_websocket_upgrade(forward))
        assert _read_exactly(client, len(early_hints + _SWITCHED)) == early_hints + _SWITCHED
        client.sendall(b"ping")
        assert _read_exactly(client, 4) == b"ping"


def test_ends_a_declined_upgrade_of_a_head_request_after_the_response_head():
    declined = b"HTTP/1.1 200 OK\r\nContent-Length: 5\r\n\r\n"
    done = threading.Event()

    def workspace(connection: socket.socket) -> None:
        with connection:
            _read_request_head(connection)
            # A response to HEAD has no body, whatever its Content-Length says. Keeps the connection
            # open past the client's read timeout, so only the relay can end the response.
            connection.sendall(declined)
            done.wait(2 * _WAIT_SECONDS)

    try:
        with _forward_to(workspace) as forward, _connect(forward.local_port) as client:
            client.sendall(
                b"HEAD / HTTP/1.1\r\n" + _host(forward) + b"\r\nConnection: Upgrade, HTTP2-Settings\r\n"
                b"Upgrade: h2c\r\nHTTP2-Settings: AAMAAABkAAQAoAAAAAIAAAAA\r\n\r\n"
            )
            assert client.makefile("rb").read() == declined
    finally:
        done.set()


def test_sends_an_upgrade_requests_body_before_the_workspace_answers():
    received = queue.Queue()
    answer = b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\n\r\nok"

    def workspace(connection: socket.socket) -> None:
        with connection:
            body = _read_request_head(connection).partition(b"\r\n\r\n")[2]
            connection.sendall(b"HTTP/1.1 100 Continue\r\n\r\n")
            # Like an app behind a gateway that ignores the upgrade, reads the body before answering.
            body += _read_exactly(connection, 5 - len(body))
            connection.sendall(answer)
            connection.settimeout(0.5)
            try:
                body += connection.recv(65536)
            except socket.timeout:
                pass
            received.put(body)

    with _forward_to(workspace) as forward, _connect(forward.local_port) as client:
        # How curl --http2 sends a POST to an http:// URL.
        client.sendall(
            b"POST /submit HTTP/1.1\r\n" + _host(forward) + b"\r\nConnection: Upgrade, HTTP2-Settings\r\n"
            b"Upgrade: h2c\r\nHTTP2-Settings: AAMAAABkAAQAoAAAAAIAAAAA\r\nExpect: 100-continue\r\n"
            b"Content-Length: 5\r\n\r\nhello"
            b"GET /next HTTP/1.1\r\n\r\n"
        )
        assert client.makefile("rb").read() == b"HTTP/1.1 100 Continue\r\n\r\n" + answer
        assert received.get(timeout=_WAIT_SECONDS) == b"hello"


def test_relays_an_early_response_to_a_client_that_reads_it_slowly_while_uploading(monkeypatch):
    monkeypatch.setattr(sandbox_mod, "_BODY_IDLE_TIMEOUT_SECONDS", 0.2)
    # Larger than the loopback socket buffers, so the relay's write blocks until the client reads.
    body = b"x" * (32 * 1024 * 1024)
    response = b"HTTP/1.1 413 Payload Too Large\r\nContent-Length: " + str(len(body)).encode() + b"\r\n\r\n" + body

    def workspace(connection: socket.socket) -> None:
        with connection:
            uploaded = _read_request_head(connection).partition(b"\r\n\r\n")[2]
            connection.sendall(response)
            # Reads the rest of the upload, then closes, as the relay's `Connection: close` asks.
            while len(uploaded) < 10 and (chunk := connection.recv(65536)):
                uploaded += chunk

    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        threading.Thread(target=_serve_each_connection, args=(listener, workspace), daemon=True).start()
        with Forward(
            host=f"http://127.0.0.1:{listener.getsockname()[1]}",
            authenticate=lambda: {"Authorization": "Bearer t"},
            name=_SANDBOX_ID,
            remote_port=10080,
        ) as forward:
            with _connect(forward.local_port) as client:
                client.sendall(b"POST /upload HTTP/1.1\r\n" + _host(forward) + b"\r\nContent-Length: 10\r\n\r\n")

                def upload_slowly() -> None:
                    for _ in range(10):
                        client.sendall(b"a")
                        time.sleep(0.05)

                uploader = threading.Thread(target=upload_slowly, daemon=True)
                uploader.start()
                # Longer than the upload idle timeout, while the upload keeps going.
                time.sleep(0.5)
                received = client.makefile("rb").read()
                uploader.join()

    assert received == response


def test_waits_for_100_continue_longer_than_the_upload_idle_timeout(monkeypatch):
    monkeypatch.setattr(sandbox_mod, "_BODY_IDLE_TIMEOUT_SECONDS", 0.2)
    answer = b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\n\r\nok"
    received = queue.Queue()

    def workspace(connection: socket.socket) -> None:
        with connection:
            _read_request_head(connection)
            # Longer than the idle timeout, as when the gateway first starts a stopped sandbox.
            time.sleep(0.5)
            connection.sendall(b"HTTP/1.1 100 Continue\r\n\r\n")
            received.put(_read_exactly(connection, 5))
            connection.sendall(answer)

    with _forward_to(workspace) as forward, _connect(forward.local_port) as client:
        client.sendall(
            b"POST /upload HTTP/1.1\r\n" + _host(forward) + b"\r\nExpect: 100-continue\r\nContent-Length: 5\r\n\r\n"
        )
        responses = client.makefile("rb")
        assert responses.readline() == b"HTTP/1.1 100 Continue\r\n"
        assert responses.readline() == b"\r\n"
        client.sendall(b"hello")
        assert received.get(timeout=_WAIT_SECONDS) == b"hello"
        assert responses.read() == answer


_OVER_LIMIT_RESPONSE = sandbox_mod._error_response(503, "Service Unavailable", "too many open connections")


@pytest.mark.parametrize(
    "request_bytes",
    [
        pytest.param(b"GET / HTTP/1.1\r\nHost: {host}\r\n\r\n", id="get"),
        # More than a head's worth, so the drain must read past the head limit.
        pytest.param(
            b"POST /upload HTTP/1.1\r\nHost: {host}\r\nContent-Length: 1048576\r\n\r\n" + b"x" * 1048576,
            id="large-upload",
        ),
    ],
)
def test_answers_503_beyond_the_connection_limit(monkeypatch, workspace, request_bytes):
    monkeypatch.setattr(sandbox_mod, "_MAX_CONNECTIONS", 1)

    with Forward(
        host=workspace.url,
        authenticate=lambda: {"Authorization": "Bearer t"},
        name=_SANDBOX_ID,
        remote_port=10080,
    ) as forward:
        with _connect(forward.local_port) as held:
            # An upgraded connection keeps its slot until it closes.
            held.sendall(_websocket_upgrade(forward))
            assert held.makefile("rb").readline().startswith(b"HTTP/1.1 101")

            with _connect(forward.local_port) as extra:
                # Like a browser, sends its request right away and reads the answer after the relay
                # has finished with the connection.
                extra.sendall(request_bytes.replace(b"{host}", f"127.0.0.1:{forward.local_port}".encode()))
                time.sleep(0.5)
                assert extra.makefile("rb").read() == _OVER_LIMIT_RESPONSE
                # Closing with request bytes unread would have reset the connection, which some
                # clients see before the response and report instead of it.
                assert extra.getsockopt(socket.SOL_SOCKET, socket.SO_ERROR) == 0


def test_answers_a_burst_of_connections_promptly(forward):
    connections = []
    try:
        # Opened before any is read, like a page load; without a deep enough listen backlog the
        # kernel drops the surplus and they wait on SYN retransmits.
        for _ in range(100):
            client = socket.socket()
            client.setblocking(False)
            client.connect_ex(("127.0.0.1", forward.local_port))
            connections.append(client)
        started = time.monotonic()
        for client in connections:
            client.setblocking(True)
            client.settimeout(_WAIT_SECONDS)
            client.sendall(b"GET /page HTTP/1.1\r\n" + _host(forward) + b"\r\n\r\n")
        for client in connections:
            assert client.makefile("rb").readline().startswith(b"HTTP/1.1 ")
        assert time.monotonic() - started < _WAIT_SECONDS
    finally:
        for client in connections:
            client.close()


def test_another_os_users_connection_does_not_take_a_slot(monkeypatch, workspace):
    monkeypatch.setattr(sandbox_mod, "_MAX_CONNECTIONS", 1)
    checks = itertools.count()
    # The first connection is another OS user's; it never sends a request.
    monkeypatch.setattr(sandbox_mod, "_is_same_user", lambda client: next(checks) > 0)

    with Forward(
        host=workspace.url,
        authenticate=lambda: {"Authorization": "Bearer t"},
        name=_SANDBOX_ID,
        remote_port=10080,
    ) as forward:
        with _connect(forward.local_port) as other:
            assert other.makefile("rb").read() == _OTHER_USER_REFUSAL
            with _connect(forward.local_port) as owner:
                owner.sendall(b"GET /page HTTP/1.1\r\n" + _host(forward) + b"\r\n\r\n")
                assert owner.makefile("rb").read() == _WORKSPACE_RESPONSE


def test_closes_a_client_that_trickles_its_head_past_the_head_timeout(monkeypatch, forward, workspace):
    # Between sends, so the relay never closes just as a byte arrives and resets the socket.
    monkeypatch.setattr(sandbox_mod, "_HEAD_TIMEOUT_SECONDS", 0.45)

    with _connect(forward.local_port) as client:

        def trickle() -> None:
            # One byte well inside the timeout each time, for longer than the timeout in total.
            try:
                for byte in b"GET /page HTTP/1.1\r\nX-Slow: yes":
                    client.sendall(bytes([byte]))
                    time.sleep(0.1)
            except OSError:
                pass

        sender = threading.Thread(target=trickle, daemon=True)
        started = time.monotonic()
        sender.start()
        assert client.makefile("rb").read() == b""
        assert time.monotonic() - started < 2
        sender.join()
    assert workspace.received.empty()


def test_aborts_an_upload_that_stalls(monkeypatch, forward, workspace):
    monkeypatch.setattr(sandbox_mod, "_BODY_IDLE_TIMEOUT_SECONDS", 0.2)

    with _connect(forward.local_port) as client:
        client.sendall(b"POST /upload HTTP/1.1\r\n" + _host(forward) + b"\r\nContent-Length: 10\r\n\r\nabc")

        _, _, body = workspace.received.get(timeout=_WAIT_SECONDS)
        assert body == b"abc"
        assert client.makefile("rb").read() == b""


def test_answers_502_when_the_workspace_is_unreachable():
    with socket.socket() as unused:
        unused.bind(("127.0.0.1", 0))
        port = unused.getsockname()[1]
    with Forward(
        host=f"http://127.0.0.1:{port}",
        authenticate=lambda: {"Authorization": "Bearer t"},
        name=_SANDBOX_ID,
        remote_port=10080,
    ) as forward:
        connection = http.client.HTTPConnection("127.0.0.1", forward.local_port, timeout=_WAIT_SECONDS)
        connection.request("GET", "/")
        response = connection.getresponse()

        assert response.status == 502
        assert response.getheader("Content-Type") == "text/plain; charset=utf-8"
        assert response.read().startswith(b"forward failed:")


def test_answers_502_without_reaching_the_workspace_when_authentication_fails(workspace):
    def fail():
        raise RuntimeError("token endpoint unavailable")

    with Forward(host=workspace.url, authenticate=fail, name=_SANDBOX_ID, remote_port=10080) as forward:
        connection = http.client.HTTPConnection("127.0.0.1", forward.local_port, timeout=_WAIT_SECONDS)
        connection.request("GET", "/")
        response = connection.getresponse()

        assert response.status == 502
        assert b"could not authenticate" in response.read()
    assert workspace.received.empty()


def test_resolves_credentials_for_each_connection(workspace):
    tokens = (f"token-{index}" for index in itertools.count())

    with Forward(
        host=workspace.url,
        authenticate=lambda: {"Authorization": f"Bearer {next(tokens)}"},
        name=_SANDBOX_ID,
        remote_port=10080,
    ) as forward:
        for _ in range(2):
            connection = http.client.HTTPConnection("127.0.0.1", forward.local_port, timeout=_WAIT_SECONDS)
            connection.request("GET", "/")
            connection.getresponse().read()

    authorizations = [workspace.received.get(timeout=_WAIT_SECONDS)[1]["authorization"] for _ in range(2)]
    assert authorizations == ["Bearer token-0", "Bearer token-1"]


def test_forwards_one_request_per_connection(forward, workspace):
    with _connect(forward.local_port) as client:
        host = _host(forward)
        client.sendall(
            b"POST /first HTTP/1.1\r\n" + host + b"\r\nContent-Length: 3\r\n\r\nabc"
            b"GET /second HTTP/1.1\r\n" + host + b"\r\n\r\n"
        )
        response = client.makefile("rb").read()

    request_line, _, body = workspace.received.get(timeout=_WAIT_SECONDS)
    assert request_line == f"POST {_PROXY_PREFIX}/first HTTP/1.1"
    assert body == b"abc"
    assert response.startswith(b"HTTP/1.1 201 Created"), response
    assert workspace.received.empty()


def test_aborts_when_the_client_stops_before_the_body_ends(forward, workspace):
    with _connect(forward.local_port) as client:
        client.sendall(b"POST /upload HTTP/1.1\r\n" + _host(forward) + b"\r\nContent-Length: 10\r\n\r\nabc")
        client.shutdown(socket.SHUT_WR)

        # The workspace sees the upload end early instead of waiting for the other 7 bytes.
        _, _, body = workspace.received.get(timeout=_WAIT_SECONDS)
        assert body == b"abc"
        assert client.makefile("rb").read() == b""


def test_drops_a_head_over_the_limit_that_arrives_in_one_read(forward, workspace):
    with _connect(forward.local_port) as client:
        client.sendall(b"GET / HTTP/1.1\r\nX-Big: " + b"a" * (70 * 1024) + b"\r\n\r\n")
        assert client.makefile("rb").read() == b""
    assert workspace.received.empty()


def test_closes_a_connection_that_never_finishes_its_head(monkeypatch, forward, workspace):
    monkeypatch.setattr(sandbox_mod, "_HEAD_TIMEOUT_SECONDS", 0.2)

    with _connect(forward.local_port) as client:
        client.sendall(b"GET / HTTP/1.1\r\nHost: x\r\n")
        assert client.recv(1) == b""
    assert workspace.received.empty()


def test_answers_502_when_the_workspace_never_completes_the_tls_handshake(monkeypatch):
    monkeypatch.setattr(sandbox_mod, "_CONNECT_TIMEOUT_SECONDS", 0.2)
    with socket.socket() as silent:
        silent.bind(("127.0.0.1", 0))
        silent.listen()
        with Forward(
            host=f"https://127.0.0.1:{silent.getsockname()[1]}",
            authenticate=lambda: {"Authorization": "Bearer t"},
            name=_SANDBOX_ID,
            remote_port=10080,
        ) as forward:
            connection = http.client.HTTPConnection("127.0.0.1", forward.local_port, timeout=_WAIT_SECONDS)
            connection.request("GET", "/")

            assert connection.getresponse().status == 502


@pytest.mark.skipif(sys.platform == "win32", reason="Windows does not reuse local addresses")
def test_rebinds_a_fixed_local_port_right_after_close(workspace):
    def forward_once(local_port):
        with Forward(
            host=workspace.url,
            authenticate=lambda: {"Authorization": "Bearer t"},
            name=_SANDBOX_ID,
            remote_port=10080,
            local_port=local_port,
        ) as forward:
            # The relay closes the local connection after the response, which leaves it in TIME_WAIT.
            connection = http.client.HTTPConnection("127.0.0.1", forward.local_port, timeout=_WAIT_SECONDS)
            connection.request("GET", "/")
            connection.getresponse().read()
            return forward.local_port

    port = forward_once(0)

    assert forward_once(port) == port


def test_url_is_the_local_http_address(forward):
    assert forward.url == f"http://127.0.0.1:{forward.local_port}"


@pytest.mark.parametrize("name", ["", "sandboxes/", "sandboxes/a/ports/9444", "sandboxes/..", "a b"])
def test_rejects_a_name_that_is_not_one_sandbox(name):
    with pytest.raises(ValueError):
        Forward(host="https://workspace.example.com", authenticate=dict, name=name, remote_port=10080)


def test_request_body_ends_after_a_chunked_body_split_across_reads():
    stream = b"3;ext=1\r\nabc\r\n10\r\n" + b"x" * 16 + b"\r\n0\r\nTrailer: t\r\n\r\n"
    body = _RequestBody(_CHUNKED)

    taken = b"".join(body.take(stream[i : i + 3]) for i in range(0, len(stream), 3))

    assert taken == stream
    assert body.complete


def test_request_body_excludes_bytes_after_the_body():
    chunked = _RequestBody(_CHUNKED)
    fixed = _RequestBody(3)

    assert chunked.take(b"0\r\n\r\nGET /next") == b"0\r\n\r\n"
    assert fixed.take(b"abcGET /next") == b"abc"
    assert chunked.complete and fixed.complete


@pytest.mark.parametrize("stream", [b"zz\r\n", b"3\r\nabcd\r\n", b"3\nabc"])
def test_request_body_rejects_malformed_chunks(stream):
    with pytest.raises(ValueError):
        _RequestBody(_CHUNKED).take(stream)


def test_close_stops_listening(forward):
    port = forward.local_port

    forward.close()

    with pytest.raises(ConnectionRefusedError):
        socket.create_connection(("127.0.0.1", port), timeout=_WAIT_SECONDS)


_TARGET = _Target(
    scheme="https",
    netloc="workspace.example.com",
    hostname="workspace.example.com",
    port=443,
    path_prefix=_PROXY_PREFIX,
    authenticate=lambda: {},
)


def test_rewrite_drops_local_credentials_and_hop_by_hop_headers():
    head = (
        b"GET http://127.0.0.1:8080/index.html?q=1 HTTP/1.1\r\n"
        b"Host: 127.0.0.1:8080\r\n"
        b"Authorization: Basic local\r\n"
        b"Connection: keep-alive, x-nominated\r\n"
        b"Keep-Alive: timeout=5\r\n"
        b"X-Nominated: dropped\r\n"
        b"Cookie: app=1"
    )

    request = _parse_request(head)

    assert not request.upgrade
    assert (
        _rewrite_head(request, _TARGET, {"Authorization": "Bearer dapi-token"})
        == (
            f"GET {_PROXY_PREFIX}/index.html?q=1 HTTP/1.1\r\n"
            "Host: workspace.example.com\r\n"
            "Authorization: Bearer dapi-token\r\n"
            "Connection: close\r\n"
            "Cookie: app=1\r\n\r\n"
        ).encode()
    )


def test_rewrite_replaces_a_local_header_whose_name_matches_an_sdk_header():
    head = b"GET /x HTTP/1.1\r\nHost: x\r\nX-Api-Key: local\r\nx-api-key: also-local"

    rewritten = _rewrite_head(_parse_request(head), _TARGET, {"X-Api-Key": "sdk"})

    assert b"local" not in rewritten
    assert rewritten.count(b"X-Api-Key: sdk") == 1


def test_rewrite_drops_local_gateway_headers():
    head = b"GET /x HTTP/1.1\r\nHost: x\r\nX-Databricks-Org-Id: 1\r\nS2S-Principal-Context-Bin: local\r\nX-App: kept"

    rewritten = _rewrite_head(_parse_request(head), _TARGET, {"Authorization": "Bearer dapi-token"})

    assert b"X-Databricks-Org-Id" not in rewritten
    assert b"S2S-" not in rewritten
    assert b"X-App: kept" in rewritten


@pytest.mark.parametrize(
    "head",
    [
        b"GARBAGE",
        b"GET /x HTTP/1.1\r\nHost: x\nX-Extra: 1",
        b"GET /x HTTP/1.1\r\nHost: x\r\n X-Folded: 1",
        b"GET /x HTTP/1.1\r\nHost : x",
        b"GET /x HTTP/1.1\r\nHost: x\x00",
        b"G(T /x HTTP/1.1\r\nHost: x",
        b"GET /x HTTP/1.0\r\nHost: x",
        b"GET http://[ HTTP/1.1\r\nHost: x",
        b"POST /x HTTP/1.1\r\nHost: x\r\nConnection: content-length\r\nContent-Length: 3",
    ],
)
def test_parse_rejects_malformed_heads(head):
    assert _parse_request(head) is None


@pytest.mark.parametrize(
    "path",
    [
        "/../../api/2.0/clusters/list",
        "/a/%2E%2e/b",
        "/a/.%2e\\b",
        "/./x?q=1",
        "/a/..;/b",
        "/a/.;v=1/b",
        "/a/..%3B/b",
        "/a;v=1/b",
        "/a/..%2Fb",
        "/a/b%5C..",
        "/a/%252e%252e/b",
        "/a/%zz/b",
        "/a/..%00/b",
        "/a/..%3F/b",
        "/a/..%23/b",
    ],
)
def test_parse_rejects_ambiguous_paths(path):
    assert _parse_request(f"GET {path} HTTP/1.1\r\nHost: x".encode()) is None


def test_rewrite_keeps_dots_inside_segments_and_queries():
    request = _parse_request(b"GET /v1.2/file..txt?next=../x;y HTTP/1.1\r\nHost: x")

    rewritten = _rewrite_head(request, _TARGET, {})

    assert rewritten.startswith(f"GET {_PROXY_PREFIX}/v1.2/file..txt?next=../x;y HTTP/1.1\r\n".encode())


def test_rewrite_keeps_percent_escapes_of_plain_text():
    request = _parse_request(b"GET /files/a%20b/%E2%9C%93 HTTP/1.1\r\nHost: x")

    rewritten = _rewrite_head(request, _TARGET, {})

    assert rewritten.startswith(f"GET {_PROXY_PREFIX}/files/a%20b/%E2%9C%93 HTTP/1.1\r\n".encode())


class _CodecChannel:
    """Replace network I/O while retaining generated RPC bindings and codecs."""

    def __init__(self, responses):
        self.responses = responses
        self.calls = []
        self.closed = 0

    def unary_stream(self, path, *, request_serializer, response_deserializer, **kwargs):
        def call(request, *, metadata):
            self.calls.append((path, request_serializer(request), metadata))
            for item in self.responses:
                if callable(item):
                    item()
                elif isinstance(item, Exception):
                    raise item
                else:
                    yield response_deserializer(item)

        return call

    def _unexpected(self, path, **kwargs):
        def call(*args, **kwargs):
            self.calls.append((path, None, None))
            raise AssertionError(f"unexpected RPC: {path}")

        return call

    stream_unary = _unexpected
    unary_unary = _unexpected

    def close(self):
        self.closed += 1


def _codec_sandbox(monkeypatch, responses):
    channel = _CodecChannel(responses)
    monkeypatch.setattr(sandbox_mod, "open_channel", lambda cfg: channel)
    return SandboxExt(_FakeApiClient()), channel


def _encoded_event(seq, **event):
    return _response(seq, **event).SerializeToString()


def test_connect_command_rejects_invalid_stdout_before_opening_a_channel(monkeypatch):
    api, channel = _codec_sandbox(monkeypatch, [])

    with pytest.raises(ValueError, match="only valid for stderr"):
        api.connect_command("sandboxes/s1", "cmd-1", stdout=StreamMode.STDOUT)

    assert channel.calls == []
    assert channel.closed == 0


@pytest.mark.parametrize(
    "responses,expected,match",
    [
        ([], RuntimeError, "no output stream"),
        ([_RpcError(grpc.StatusCode.PERMISSION_DENIED)], _RpcError, None),
    ],
)
def test_connect_command_closes_a_failed_attachment(monkeypatch, responses, expected, match):
    api, channel = _codec_sandbox(monkeypatch, responses)

    with pytest.raises(expected, match=match) as caught:
        api.connect_command("sandboxes/s1", "cmd-1")

    if responses:
        assert caught.value is responses[0]
    assert (len(channel.calls), channel.closed) == (1, 1)


@pytest.mark.parametrize("attach", [False, True], ids=["execute", "attach"])
def test_command_closes_stream_when_reader_thread_cannot_start(monkeypatch, attach):
    api, channel = _codec_sandbox(
        monkeypatch,
        [_encoded_event(1, start=pb.StartEvent(command_id="cmd-1", pid=9))],
    )
    failure = RuntimeError("cannot start reader thread")

    def fail_thread_start(self):
        raise failure

    # Model the OS refusing a thread while running the real command setup.
    monkeypatch.setattr(threading.Thread, "start", fail_thread_start)

    with pytest.raises(RuntimeError, match="cannot start reader thread") as caught:
        if attach:
            api.connect_command("sandboxes/s1", "cmd-1")
        else:
            api.execute_command("sandboxes/s1", "/bin/bash")

    assert (caught.value is failure, channel.closed, len(channel.calls)) == (True, 1, 1)


def test_connect_command_appends_each_replayed_event_only_once(monkeypatch):
    api, channel = _codec_sandbox(
        monkeypatch,
        [
            _encoded_event(1, start=pb.StartEvent(command_id="cmd-1", pid=9)),
            _encoded_event(2, data=pb.DataEvent(stdout=b"first")),
            _encoded_event(2, data=pb.DataEvent(stdout=b"first")),
            _encoded_event(1, data=pb.DataEvent(stdout=b"stale")),
            _encoded_event(3, data=pb.DataEvent(stdout=b"second")),
            _encoded_event(4, end=pb.EndEvent(exit_code=0)),
        ],
    )

    process = api.connect_command("sandboxes/s1", "cmd-1")

    assert process.wait(timeout=5) == 0
    assert process.stdout.read() == "firstsecond"
    assert channel.closed == 1


@pytest.mark.parametrize("attach", [False, True], ids=["execute", "attach"])
@pytest.mark.parametrize("replay_count", [1, 2])
def test_command_reconnects_after_duplicate_only_streams(monkeypatch, attach, replay_count):
    initial = [
        _encoded_event(1, start=pb.StartEvent(command_id="cmd-1", pid=9)),
        _encoded_event(2, data=pb.DataEvent(stdout=b"first")),
        _encoded_event(3, data=pb.DataEvent(stderr=b"warning")),
        _RpcError(grpc.StatusCode.UNAVAILABLE),
    ]
    replay = [
        _encoded_event(2, data=pb.DataEvent(stdout=b"first")),
        _encoded_event(3, data=pb.DataEvent(stderr=b"warning")),
        _RpcError(grpc.StatusCode.UNAVAILABLE),
    ]
    final = [
        _encoded_event(4, data=pb.DataEvent(stdout=b"second")),
        _encoded_event(5, end=pb.EndEvent(exit_code=0)),
    ]
    channels = [_CodecChannel(initial), *[_CodecChannel(replay) for _ in range(replay_count)], _CodecChannel(final)]
    pending = iter(channels)
    monkeypatch.setattr(sandbox_mod, "open_channel", lambda cfg: next(pending))
    api = SandboxExt(_FakeApiClient())

    process = (
        api.connect_command("sandboxes/s1", "cmd-1") if attach else api.execute_command("sandboxes/s1", "/bin/bash")
    )

    assert (
        process.wait(timeout=5),
        process.pid,
        process.stdout.read(),
        process.stderr.read(),
        [channel.closed for channel in channels],
        [
            (
                pb.AttachCommandRequest.FromString(request).command_id,
                pb.AttachCommandRequest.FromString(request).last_sequence_number,
            )
            for channel in channels[1:]
            for _, request, _ in channel.calls
        ],
    ) == (0, 9, "firstsecond", "warning", [1] * len(channels), [("cmd-1", 3)] * (replay_count + 1))


@pytest.mark.parametrize("attach", [False, True], ids=["execute", "attach"])
def test_bash_wait_reports_a_terminal_event_without_an_exit_code(monkeypatch, attach):
    api, channel = _codec_sandbox(
        monkeypatch,
        [
            _encoded_event(1, start=pb.StartEvent(command_id="cmd-1", pid=9)),
            _encoded_event(2, data=pb.DataEvent(stdout=b"partial output")),
            _encoded_event(3, end=pb.EndEvent()),
        ],
    )
    process = (
        api.connect_command("sandboxes/s1", "cmd-1") if attach else api.execute_command("sandboxes/s1", "/bin/bash")
    )

    assert (process.wait(timeout=5), process.exit_code, process.stdout.read(), channel.closed) == (
        None,
        None,
        "partial output",
        1,
    )


@pytest.mark.parametrize(
    "terminal_payload",
    [b"\x18\x01", b"\x18\x02", b"\x18\x03"],
    ids=["completed", "timed-out", "failed"],
)
def test_connect_command_wait_preserves_absent_python_exit_code(monkeypatch, terminal_payload):
    # The daemon's terminal status is field 3; this SDK schema does not yet define it.
    # Decode its actual wire representation without adding new protocol fields.
    terminal = pb.EndEvent.FromString(terminal_payload)
    api, channel = _codec_sandbox(
        monkeypatch,
        [
            _encoded_event(1, start=pb.StartEvent(command_id="cmd-1")),
            _encoded_event(2, data=pb.DataEvent(stdout=b"python output")),
            _encoded_event(3, end=terminal),
        ],
    )

    process = api.connect_command("sandboxes/s1", "cmd-1")

    assert (process.wait(timeout=5), process.pid, process.exit_code, process.stdout.read(), channel.closed) == (
        None,
        None,
        None,
        "python output",
        1,
    )


@pytest.mark.parametrize("attach", [False, True], ids=["execute", "attach"])
@pytest.mark.parametrize("pid", [None, 0, 9], ids=["absent", "zero", "positive"])
def test_connect_command_does_not_invent_an_absent_pid(monkeypatch, attach, pid):
    api, channel = _codec_sandbox(
        monkeypatch,
        [
            _encoded_event(1, start=pb.StartEvent(command_id="cmd-1", pid=pid)),
            _encoded_event(2, end=pb.EndEvent(exit_code=0)),
        ],
    )

    process = (
        api.connect_command("sandboxes/s1", "cmd-1") if attach else api.execute_command("sandboxes/s1", "/bin/bash")
    )

    assert (
        process.wait(timeout=5),
        process.pid,
        process.exit_code,
        process.stdout.read(),
        process.stderr.read(),
        channel.closed,
    ) == (0, pid, 0, "", "", 1)
