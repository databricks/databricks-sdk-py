import json
import socket
import threading
from dataclasses import replace
from http.client import HTTPException, IncompleteRead
from typing import Optional

import pytest
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from databricks.sdk import WorkspaceClient
from databricks.sdk._sse import DEFAULT_MAX_FRAME_SIZE, SSEFrameTooLargeError
from databricks.sdk.errors import DatabricksError, NotFound
from databricks.sdk.mixins.genie_agents import (
    GenieAgentAssetCitation,
    GenieAgentExecutionMode,
    GenieAgentElicitationResponseParam,
    GenieAgentInputMessageParam,
    GenieAgentResponseInputParam,
    GenieAgentFunctionCallItem,
    GenieAgentFunctionCallOutputItem,
    GenieAgentsExt,
    GenieAgentResponseStream,
    GenieAgentStreamInterruptedError,
    GenieAgentMessageItem,
    GenieAgentOutputTextContent,
    GenieAgentResponse,
    GenieAgentResponseError,
    GenieAgentResponseCompletedEvent,
    GenieAgentResponseCreatedEvent,
    GenieAgentResponseFailedEvent,
    GenieAgentResponseOutputItemAddedEvent,
    GenieAgentResponseOutputItemDoneEvent,
    GenieAgentUnknownItem,
)

from databricks.sdk.mixins._responses import ResponseStreamEvent
from databricks.sdk.service.dashboards import GenieAPI

from .fixture_server import http_fixture_server
from .sse_server import SseServer, sse_frame

AGENT_ID = "01f0agent"


def _response(status: str, output: Optional[list] = None, **extra) -> dict:
    return {
        "id": "resp-1",
        "status": status,
        "output": output or [],
        "conversation_id": "conv-1",
        "model": "genie-agent",
        "object": "response",
        **extra,
    }


SQL_CALL = {
    "type": "function_call",
    "id": "fc-1",
    "call_id": "call-1",
    "status": "completed",
    "name": "execute_sql",
    "arguments": '{"query": "SELECT name, revenue FROM customers ORDER BY revenue DESC LIMIT 2"}',
}
SQL_OUTPUT = {
    "type": "function_call_output",
    "id": "fo-1",
    "call_id": "call-1",
    "status": "completed",
    "output": {
        "status": "completed",
        "columns": [{"name": "name", "type": "STRING"}, {"name": "revenue", "type": "DOUBLE"}],
        "rows": [["Acme", 1200.5], ["Globex", 980.0]],
        "returned_row_count": 2,
        "truncated": False,
    },
}
ANSWER = {
    "type": "message",
    "id": "msg-1",
    "role": "assistant",
    "status": "completed",
    "content": [
        {
            "type": "output_text",
            "text": "Your top customers are Acme and Globex — café ☕ included.",
            "annotations": [
                {
                    "type": "databricks_asset_citation",
                    "title": "customers",
                    "asset_type": "table",
                    "identifier": "main.sales.customers",
                    "index": 0,
                }
            ],
        }
    ],
}

# The events of a typical successful response, as (SSE event name, JSON payload).
HAPPY_PATH = [
    ("response.created", {"type": "response.created", "sequence_number": 0, "response": _response("in_progress")}),
    (
        "response.output_item.added",
        {
            "type": "response.output_item.added",
            "sequence_number": 1,
            "output_index": 0,
            "item": {**SQL_CALL, "status": "in_progress"},
        },
    ),
    (
        "response.output_item.done",
        {"type": "response.output_item.done", "sequence_number": 2, "output_index": 0, "item": SQL_CALL},
    ),
    (
        "response.output_item.done",
        {"type": "response.output_item.done", "sequence_number": 4, "output_index": 1, "item": SQL_OUTPUT},
    ),
    # An event type and an item type newer than this SDK.
    ("response.usage.updated", {"type": "response.usage.updated", "tokens": 42}),
    (
        "response.output_item.done",
        {
            "type": "response.output_item.done",
            "sequence_number": 6,
            "output_index": 2,
            "item": {"type": "chart", "id": "chart-1", "spec": {"mark": "bar"}},
        },
    ),
    (
        "response.output_item.done",
        {"type": "response.output_item.done", "sequence_number": 7, "output_index": 3, "item": ANSWER},
    ),
    (
        "response.completed",
        {
            "type": "response.completed",
            "sequence_number": 8,
            "response": _response("completed", [SQL_CALL, SQL_OUTPUT, ANSWER]),
        },
    ),
]


# What the SDK builds from the JSON above.
SQL_CALL_ITEM = GenieAgentFunctionCallItem(
    id="fc-1", status="completed", call_id="call-1", name="execute_sql", arguments=SQL_CALL["arguments"]
)
SQL_OUTPUT_ITEM = GenieAgentFunctionCallOutputItem(
    id="fo-1", status="completed", call_id="call-1", output=SQL_OUTPUT["output"]
)
ANSWER_ITEM = GenieAgentMessageItem(
    id="msg-1",
    status="completed",
    role="assistant",
    content=[
        GenieAgentOutputTextContent(
            text="Your top customers are Acme and Globex — café ☕ included.",
            annotations=[
                GenieAgentAssetCitation(
                    title="customers", asset_type="table", identifier="main.sales.customers", index=0
                )
            ],
        )
    ],
)


def _typed_response(status: str, output: Optional[list] = None, **extra) -> GenieAgentResponse:
    return GenieAgentResponse(
        id="resp-1", status=status, output=output or [], conversation_id="conv-1", model="genie-agent", **extra
    )


# The typed payload of each HAPPY_PATH event; None for the event type this SDK does not model.
HAPPY_PATH_PAYLOADS = [
    GenieAgentResponseCreatedEvent(response=_typed_response("in_progress"), sequence_number=0),
    GenieAgentResponseOutputItemAddedEvent(
        item=replace(SQL_CALL_ITEM, status="in_progress"), output_index=0, sequence_number=1
    ),
    GenieAgentResponseOutputItemDoneEvent(item=SQL_CALL_ITEM, output_index=0, sequence_number=2),
    GenieAgentResponseOutputItemDoneEvent(item=SQL_OUTPUT_ITEM, output_index=1, sequence_number=4),
    None,
    # An unknown item type inside a known event keeps its raw JSON.
    GenieAgentResponseOutputItemDoneEvent(
        item=GenieAgentUnknownItem(type="chart", raw={"type": "chart", "id": "chart-1", "spec": {"mark": "bar"}}),
        output_index=2,
        sequence_number=6,
    ),
    GenieAgentResponseOutputItemDoneEvent(item=ANSWER_ITEM, output_index=3, sequence_number=7),
    GenieAgentResponseCompletedEvent(
        response=_typed_response("completed", [SQL_CALL_ITEM, SQL_OUTPUT_ITEM, ANSWER_ITEM]), sequence_number=8
    ),
]


def _client(host: str) -> WorkspaceClient:
    return WorkspaceClient(host=host, token="test-token")


def test_workspace_client_exposes_the_genie_agents_mixin():
    client = _client("http://localhost")
    assert type(client.genie_agents) is GenieAgentsExt
    # The chat-mode Genie client is left as generated.
    assert type(client.genie) is GenieAPI


def test_create_response_streams_typed_events():
    # Three-byte chunks split JSON, multi-byte characters and line endings mid-way.
    server = SseServer([sse_frame(*e) for e in HAPPY_PATH], chunk_size=3)
    with http_fixture_server(server) as host:
        with _client(host).genie_agents.create_response(AGENT_ID, "What were our top customers?") as stream:
            events = list(stream)

    request = server.requests[0]
    assert request["method"] == "POST"
    assert request["path"] == f"/api/2.0/genie/agents/{AGENT_ID}/responses"
    assert request["headers"]["Authorization"] == "Bearer test-token"
    assert request["headers"]["Accept"] == "text/event-stream"
    assert "databricks-sdk-py/" in request["headers"]["User-Agent"]
    assert request["body"] == {
        "input": [
            {
                "type": "message",
                "role": "user",
                "content": [{"type": "input_text", "text": "What were our top customers?"}],
            }
        ]
    }

    # An unknown event type has no typed payload; its raw JSON is kept in data.
    assert events == [
        ResponseStreamEvent(type=name, data=data, payload=payload)
        for (name, data), payload in zip(HAPPY_PATH, HAPPY_PATH_PAYLOADS)
    ]
    assert events[-1].payload.response.output_text == "Your top customers are Acme and Globex — café ☕ included."
    assert (stream.conversation_id, stream.response_id) == ("conv-1", "resp-1")
    assert stream.final_response is events[-1].payload.response


@pytest.mark.parametrize("chunked", [True, False], ids=["chunked", "not chunked"])
def test_create_response_yields_events_before_the_response_ends(chunked):
    release = threading.Event()
    server = SseServer([sse_frame(*e) for e in HAPPY_PATH], pause_after_first=release, chunked=chunked)
    with http_fixture_server(server) as host:
        with _client(host).genie_agents.create_response(AGENT_ID, "question") as stream:
            first = next(stream)
            # The server is still holding back every later event.
            assert not release.is_set()
            assert first == ResponseStreamEvent(
                type=HAPPY_PATH[0][0], data=HAPPY_PATH[0][1], payload=HAPPY_PATH_PAYLOADS[0]
            )
            assert stream.conversation_id == "conv-1"
            release.set()
            assert stream.until_done() == _typed_response("completed", [SQL_CALL_ITEM, SQL_OUTPUT_ITEM, ANSWER_ITEM])


@pytest.mark.parametrize(
    "options, expected_fields",
    [
        ({}, {}),
        ({"execution_mode": GenieAgentExecutionMode.STANDARD}, {"execution_mode": "STANDARD"}),
        ({"execution_mode": GenieAgentExecutionMode.FLASH}, {"execution_mode": "FLASH"}),
        ({"enable_viz": True}, {"enable_viz": True}),
        ({"enable_viz": False}, {"enable_viz": False}),
        (
            {"execution_mode": GenieAgentExecutionMode.FLASH, "enable_viz": True},
            {"execution_mode": "FLASH", "enable_viz": True},
        ),
    ],
)
def test_create_response_follow_up_sends_optional_fields(options, expected_fields):
    server = SseServer([sse_frame(*HAPPY_PATH[0]), sse_frame(*HAPPY_PATH[-1])])
    items = [{"type": "message", "role": "user", "content": [{"type": "input_text", "text": "By region?"}]}]
    with http_fixture_server(server) as host:
        response = (
            _client(host)
            .genie_agents.create_response(AGENT_ID, items, conversation_id="conv-1", **options)
            .until_done()
        )

    assert server.requests[0]["body"] == {"input": items, "conversation_id": "conv-1", **expected_fields}
    assert response == _typed_response("completed", [SQL_CALL_ITEM, SQL_OUTPUT_ITEM, ANSWER_ITEM])


@pytest.mark.parametrize(
    "items",
    [
        [
            GenieAgentInputMessageParam(
                type="message", role="user", content=[{"type": "input_text", "text": "By region?"}]
            )
        ],
        [
            GenieAgentElicitationResponseParam(
                type="elicitation_response", elicitation_id="el-1", action="accept", scope="once"
            ),
            GenieAgentElicitationResponseParam(type="elicitation_response", elicitation_id="el-2", action="decline"),
        ],
    ],
    ids=["user-message", "prompt-answers"],
)
def test_create_response_sends_typed_input_items_unchanged(items: GenieAgentResponseInputParam):
    server = SseServer([sse_frame(*HAPPY_PATH[0]), sse_frame(*HAPPY_PATH[-1])])
    with http_fixture_server(server) as host:
        _client(host).genie_agents.create_response(AGENT_ID, items, conversation_id="conv-1").until_done()

    assert server.requests[0]["body"] == {"input": [dict(item) for item in items], "conversation_id": "conv-1"}


def test_create_response_failure_is_a_terminal_event():
    failed = _response("failed", error={"type": "server_error", "message": "warehouse stopped", "code": "timeout"})
    failed_event = {"type": "response.failed", "response": failed}
    server = SseServer([sse_frame(*HAPPY_PATH[0]), sse_frame("response.failed", failed_event)])
    with http_fixture_server(server) as host:
        events = list(_client(host).genie_agents.create_response(AGENT_ID, "question"))

    assert events == [
        ResponseStreamEvent(type=HAPPY_PATH[0][0], data=HAPPY_PATH[0][1], payload=HAPPY_PATH_PAYLOADS[0]),
        ResponseStreamEvent(
            type="response.failed",
            data=failed_event,
            payload=GenieAgentResponseFailedEvent(
                response=_typed_response(
                    "failed",
                    error=GenieAgentResponseError(type="server_error", message="warehouse stopped", code="timeout"),
                )
            ),
        ),
    ]


def test_create_response_reports_a_stream_that_ends_without_a_terminal_event():
    server = SseServer([sse_frame(*e) for e in HAPPY_PATH[:3]])
    with http_fixture_server(server) as host:
        stream = _client(host).genie_agents.create_response(AGENT_ID, "question")
        received = []
        with pytest.raises(GenieAgentStreamInterruptedError) as raised:
            for event in stream:
                received.append(event)

    assert received == [
        ResponseStreamEvent(type=name, data=data, payload=payload)
        for (name, data), payload in zip(HAPPY_PATH[:3], HAPPY_PATH_PAYLOADS[:3])
    ]
    # Enough to recover through w.genie.get_message.
    assert raised.value.conversation_id == "conv-1"
    assert raised.value.response_id == "resp-1"


@pytest.mark.parametrize(
    "error",
    [
        socket.timeout("read timed out"),
        OSError("socket closed"),
        HTTPException("invalid HTTP response"),
        IncompleteRead(b"partial", 20),
    ],
    ids=["socket-timeout", "os-error", "http-error", "incomplete-read"],
)
def test_create_response_preserves_ids_on_transport_errors(error, monkeypatch):
    server = SseServer([sse_frame(*HAPPY_PATH[0])], chunked=False)
    with http_fixture_server(server) as host:
        with _client(host).genie_agents.create_response(AGENT_ID, "question") as stream:
            first = next(stream)

            def fail_read(*args, **kwargs):
                raise error

            # Inject the transport failure after a real response.created frame, not in the SDK parser.
            monkeypatch.setattr(stream._response.raw, "read1", fail_read, raising=False)
            with pytest.raises(GenieAgentStreamInterruptedError) as raised:
                stream.until_done()

    assert first == ResponseStreamEvent(type=HAPPY_PATH[0][0], data=HAPPY_PATH[0][1], payload=HAPPY_PATH_PAYLOADS[0])
    assert (raised.value.conversation_id, raised.value.response_id, stream.final_response) == ("conv-1", "resp-1", None)
    assert raised.value.__cause__ is error
    assert stream._response.raw.closed
    assert len(server.requests) == 1


def test_create_response_preserves_ids_when_a_frame_is_too_large():
    server = SseServer([sse_frame(*HAPPY_PATH[0]), b"data: " + b"x" * DEFAULT_MAX_FRAME_SIZE])
    with http_fixture_server(server) as host:
        with _client(host).genie_agents.create_response(AGENT_ID, "question") as stream:
            first = next(stream)
            with pytest.raises(GenieAgentStreamInterruptedError) as raised:
                stream.until_done()

    assert first == ResponseStreamEvent(type=HAPPY_PATH[0][0], data=HAPPY_PATH[0][1], payload=HAPPY_PATH_PAYLOADS[0])
    assert (raised.value.conversation_id, raised.value.response_id, stream.final_response) == ("conv-1", "resp-1", None)
    assert type(raised.value.__cause__) is SSEFrameTooLargeError
    assert str(raised.value.__cause__) == f"SSE frame exceeds {DEFAULT_MAX_FRAME_SIZE} characters"
    assert stream._response.raw.closed
    assert len(server.requests) == 1


def test_create_response_is_never_retried():
    attempts = []

    def drop_connection(h) -> None:
        attempts.append(h.path)
        h.connection.close()

    with http_fixture_server(drop_connection) as host:
        with pytest.raises(requests.ConnectionError):
            _client(host).genie_agents.create_response(AGENT_ID, "question")

    assert len(attempts) == 1


def test_create_response_refuses_a_redirect_instead_of_following_it():
    attempts = []

    def redirect(h) -> None:
        attempts.append(h.path)
        h.send_response(307)
        h.send_header("Location", f"/api/2.0/genie/agents/{AGENT_ID}/responses-elsewhere")
        h.end_headers()

    with http_fixture_server(redirect) as host:
        with pytest.raises(DatabricksError, match="redirected with HTTP 307.*responses-elsewhere"):
            _client(host).genie_agents.create_response(AGENT_ID, "question")

    assert len(attempts) == 1


def test_create_response_refuses_an_http_adapter_that_retries_post():
    # A caller-supplied adapter retries below the SDK, where create_response cannot stop it.
    adapter = HTTPAdapter(max_retries=Retry(total=3, allowed_methods=None))
    attempts = []

    with http_fixture_server(lambda h: attempts.append(h.path)) as host:
        client = WorkspaceClient(host=host, token="test-token", http_adapter=adapter)
        with pytest.raises(ValueError, match="retries POST requests"):
            client.genie_agents.create_response(AGENT_ID, "question")

    assert attempts == []


def test_create_response_agent_id_cannot_address_another_route():
    server = SseServer([sse_frame(*HAPPY_PATH[0]), sse_frame(*HAPPY_PATH[-1])])
    with http_fixture_server(server) as host:
        _client(host).genie_agents.create_response("a b?c", "question").until_done()

    assert server.requests[0]["path"] == "/api/2.0/genie/agents/a%20b%3Fc/responses"


@pytest.mark.parametrize("agent_id", ["..", ".", "", "a/b", "a/../b"])
def test_dot_segment_ids_are_refused_before_any_request(agent_id, requests_mock):
    genie_agents = _client("http://localhost").genie_agents

    with pytest.raises(ValueError, match="cannot be used as a URL path segment"):
        genie_agents.create_response(agent_id, "question")

    assert requests_mock.request_history == []


def test_create_response_selects_the_configured_workspace():
    server = SseServer([sse_frame(*HAPPY_PATH[0]), sse_frame(*HAPPY_PATH[-1])])
    with http_fixture_server(server) as host:
        client = WorkspaceClient(host=host, token="test-token", workspace_id="1234")
        client.genie_agents.create_response(AGENT_ID, "question").until_done()

    assert server.requests[0]["headers"]["X-Databricks-Workspace-Id"] == "1234"


def test_create_response_raises_api_errors_before_streaming(requests_mock):
    requests_mock.post(
        f"http://localhost/api/2.0/genie/agents/{AGENT_ID}/responses",
        status_code=404,
        json={"error_code": "FEATURE_DISABLED", "message": "Agent Mode is not enabled"},
    )
    with pytest.raises(NotFound, match="Agent Mode is not enabled"):
        _client("http://localhost").genie_agents.create_response(AGENT_ID, "question")


def test_walkthrough_prints_a_streamed_conversation(capsys):
    release = threading.Event()
    release.set()
    server = SseServer([sse_frame(*e) for e in HAPPY_PATH], pause_after_first=release, chunk_size=16)
    with http_fixture_server(server) as host:
        w = _client(host)
        with capsys.disabled():
            print("\n--- w.genie_agents.create_response(agent_id, 'What were our top customers?') ---")
            stream: GenieAgentResponseStream
            with w.genie_agents.create_response(AGENT_ID, "What were our top customers?") as stream:
                for event in stream:
                    payload = event.payload
                    if isinstance(payload, GenieAgentResponseCreatedEvent):
                        print(f"[created]   conversation={payload.response.conversation_id} id={payload.response.id}")
                    elif isinstance(payload, GenieAgentResponseOutputItemDoneEvent):
                        item = payload.item
                        if isinstance(item, GenieAgentFunctionCallItem):
                            print(f"[tool call] {item.name}: {json.loads(item.arguments)['query']}")
                        elif isinstance(item, GenieAgentFunctionCallOutputItem):
                            print(f"[tool rows] {item.output['rows']}")
                        elif isinstance(item, GenieAgentMessageItem):
                            print(f"[answer]    {item.text}")
                        else:
                            print(f"[item]      unmodelled item type {item.type!r}")
                    elif isinstance(payload, GenieAgentResponseCompletedEvent):
                        print(f"[completed] status={payload.response.status}")
                    elif payload is None:
                        print(f"[unknown]   {event.type} {event.data}")
            print(f"--- stream.conversation_id={stream.conversation_id} for the follow-up ---")
    assert stream.final_response == _typed_response("completed", [SQL_CALL_ITEM, SQL_OUTPUT_ITEM, ANSWER_ITEM])


def test_events_can_be_handled_without_importing_any_event_or_item_class():
    server = SseServer([sse_frame(*e) for e in HAPPY_PATH])
    seen = []
    with http_fixture_server(server) as host:
        with _client(host).genie_agents.create_response(AGENT_ID, "question") as stream:
            for event in stream:
                if event.type == "response.created":
                    seen.append(("created", event.payload.response.conversation_id))
                elif event.type == "response.output_item.done":
                    item = event.payload.item
                    if item.type == "function_call":
                        seen.append(("tool", item.name))
                    elif item.type == "function_call_output":
                        seen.append(("rows", len(item.output["rows"])))
                    elif item.type == "message":
                        seen.append(("answer", item.content[0].type, item.content[0].annotations[0].type))
                    else:
                        seen.append(("other", item.type))
                elif event.type == "response.completed":
                    seen.append(("completed", event.payload.response.status))

    assert seen == [
        ("created", "conv-1"),
        ("tool", "execute_sql"),
        ("rows", 2),
        ("other", "chart"),
        ("answer", "output_text", "databricks_asset_citation"),
        ("completed", "completed"),
    ]
