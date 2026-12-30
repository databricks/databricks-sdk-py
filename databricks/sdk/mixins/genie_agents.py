"""Genie Agents Agent Mode: streaming responses.

Extends the generated Genie Agents service with the Agent Mode Responses API, served as Server-Sent Events.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Callable, Dict, List, Literal, Optional, TypedDict, Union

from databricks.sdk.mixins._responses import (
    Json,
    OutputItemEvent,
    ResponseEventParser,
    ResponseLifecycleEvent,
    ResponseStream,
    ResponseStreamEvent,
    ResponseStreamInterruptedError,
    user_message_input,
)
from databricks.sdk._sse import open_event_stream, path_segment
from databricks.sdk.service.genieagents import GenieAgentsAPI


@dataclass
class GenieAgentAssetCitation:
    """Links response text to a Databricks asset."""

    type = "databricks_asset_citation"

    title: Optional[str] = None
    asset_type: Optional[str] = None
    identifier: Optional[str] = None
    index: Optional[int] = None

    @classmethod
    def from_dict(cls, d: Json) -> "GenieAgentAssetCitation":
        return cls(
            title=d.get("title"), asset_type=d.get("asset_type"), identifier=d.get("identifier"), index=d.get("index")
        )


@dataclass
class GenieAgentUnknownAnnotation:
    """An annotation type this SDK version does not model."""

    type: Optional[str]
    raw: Json


GenieAgentAnnotation = Union[GenieAgentAssetCitation, GenieAgentUnknownAnnotation]


def _annotation_from_dict(d: Json) -> GenieAgentAnnotation:
    if d.get("type") == "databricks_asset_citation":
        return GenieAgentAssetCitation.from_dict(d)
    return GenieAgentUnknownAnnotation(type=d.get("type"), raw=d)


@dataclass
class GenieAgentInputTextContent:
    type = "input_text"

    text: Optional[str] = None


@dataclass
class GenieAgentOutputTextContent:
    type = "output_text"

    text: Optional[str] = None
    annotations: List[GenieAgentAnnotation] = field(default_factory=list)
    metadata: Optional[Json] = None


@dataclass
class GenieAgentReasoningTextContent:
    type = "reasoning_text"

    text: Optional[str] = None


@dataclass
class GenieAgentUnknownContent:
    """A content type this SDK version does not model."""

    type: Optional[str]
    raw: Json


GenieAgentContent = Union[
    GenieAgentInputTextContent, GenieAgentOutputTextContent, GenieAgentReasoningTextContent, GenieAgentUnknownContent
]


def _content_from_dict(d: Json) -> GenieAgentContent:
    kind = d.get("type")
    if kind == "input_text":
        return GenieAgentInputTextContent(text=d.get("text"))
    if kind == "output_text":
        return GenieAgentOutputTextContent(
            text=d.get("text"),
            annotations=[_annotation_from_dict(a) for a in d.get("annotations") or []],
            metadata=d.get("metadata"),
        )
    if kind == "reasoning_text":
        return GenieAgentReasoningTextContent(text=d.get("text"))
    return GenieAgentUnknownContent(type=kind, raw=d)


@dataclass
class _ItemBase:
    id: Optional[str] = None
    status: Optional[str] = None
    metadata: Optional[Json] = None
    created_at: Optional[float] = None
    completed_at: Optional[float] = None

    @staticmethod
    def _base(d: Json) -> Json:
        return {k: d.get(k) for k in ("id", "status", "metadata", "created_at", "completed_at")}


@dataclass
class GenieAgentMessageItem(_ItemBase):
    """A user question, an assistant report or a system error.

    Assistant ``content`` holds ``output_text`` parts. A part that is a table carries ``metadata`` with its
    columns, preview rows, total row count, status and SQL. In a conversation's stored items, the user's
    question is a message whose ``id`` ends with ``_input``.
    """

    type = "message"

    role: Optional[str] = None
    content: List[GenieAgentContent] = field(default_factory=list)

    @property
    def text(self) -> str:
        """The concatenated text of all text content."""
        return "".join(c.text or "" for c in self.content if not isinstance(c, GenieAgentUnknownContent))

    @classmethod
    def from_dict(cls, d: Json) -> "GenieAgentMessageItem":
        return cls(role=d.get("role"), content=[_content_from_dict(c) for c in d.get("content") or []], **cls._base(d))


@dataclass
class GenieAgentReasoningItem(_ItemBase):
    """The agent's reasoning. ``content`` holds ``reasoning_text`` parts."""

    type = "reasoning"

    content: List[GenieAgentContent] = field(default_factory=list)
    summary: List[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, d: Json) -> "GenieAgentReasoningItem":
        return cls(
            content=[_content_from_dict(c) for c in d.get("content") or []],
            summary=list(d.get("summary") or []),
            **cls._base(d),
        )


@dataclass
class GenieAgentFunctionCallItem(_ItemBase):
    """A SQL query the agent runs.

    ``name`` is ``execute_sql`` and ``arguments`` is a JSON string. The query's result is the
    :class:`GenieAgentFunctionCallOutputItem` with the same ``call_id``.
    """

    type = "function_call"

    call_id: Optional[str] = None
    name: Optional[str] = None
    arguments: Optional[str] = None

    @classmethod
    def from_dict(cls, d: Json) -> "GenieAgentFunctionCallItem":
        return cls(call_id=d.get("call_id"), name=d.get("name"), arguments=d.get("arguments"), **cls._base(d))


@dataclass
class GenieAgentFunctionCallOutputItem(_ItemBase):
    """The result of a SQL query. Its ``id`` is ``{call_id}_output``.

    When the query completed, ``output`` holds the query title followed by a Markdown table. ``output`` is
    kept as returned by the service.
    """

    type = "function_call_output"

    call_id: Optional[str] = None
    name: Optional[str] = None
    output: Any = None

    @classmethod
    def from_dict(cls, d: Json) -> "GenieAgentFunctionCallOutputItem":
        return cls(call_id=d.get("call_id"), name=d.get("name"), output=d.get("output"), **cls._base(d))


@dataclass
class GenieAgentMcpCallItem(_ItemBase):
    """A call to an MCP connector tool.

    ``server_label`` is the connector, ``name`` the tool and ``arguments`` a JSON string. The connector's
    output is not returned. A tool that the connector marks as read-only runs right away. Any other tool
    waits for a tool approval, unless it was approved for the conversation.

    ``status`` is ``in_progress`` while the call runs or waits for an approval, ``completed`` when it ran,
    ``failed`` when it returned an error, and ``incomplete`` when the user declined it or its turn failed or
    was cancelled. When the call waited for an approval, ``approval_request_id`` is the ``id`` of that
    :class:`GenieAgentElicitationItem`.
    """

    type = "mcp_call"

    server_label: Optional[str] = None
    name: Optional[str] = None
    arguments: Optional[str] = None
    approval_request_id: Optional[str] = None

    @classmethod
    def from_dict(cls, d: Json) -> "GenieAgentMcpCallItem":
        return cls(
            server_label=d.get("server_label"),
            name=d.get("name"),
            arguments=d.get("arguments"),
            approval_request_id=d.get("approval_request_id"),
            **cls._base(d),
        )


@dataclass
class GenieAgentElicitationItem(_ItemBase):
    """A prompt that waits for the caller. ``elicitation_type`` is ``tool_call_approval`` or ``oauth_login``.

    A tool approval ends its turn with ``response.incomplete``, and a new question is refused until it is
    answered. It carries ``server_label``, ``name``, ``display_name`` and ``arguments`` where present.

    A sign-in prompt is the last item of a turn that ends with ``response.completed``. It carries
    ``server_label``, ``display_name`` and ``url``, the Databricks sign-in page for the connector. Open the
    ``url`` to sign in, then ask the question again or answer the prompt with ``accept``.

    Answer a prompt by passing :class:`GenieAgentElicitationResponseParam` items as the ``input`` of a new
    ``create_response`` call on the same conversation. Prompts appear only when a user calls the API: a
    request from a service principal runs without the agent's MCP connectors.
    """

    type = "elicitation"

    elicitation_type: Optional[str] = None
    message: Optional[str] = None
    name: Optional[str] = None
    arguments: Optional[str] = None
    server_label: Optional[str] = None
    display_name: Optional[str] = None
    url: Optional[str] = None

    @classmethod
    def from_dict(cls, d: Json) -> "GenieAgentElicitationItem":
        return cls(
            elicitation_type=d.get("elicitation_type"),
            message=d.get("message"),
            name=d.get("name"),
            arguments=d.get("arguments"),
            server_label=d.get("server_label"),
            display_name=d.get("display_name"),
            url=d.get("url"),
            **cls._base(d),
        )


@dataclass
class GenieAgentUnknownItem:
    """An output item type this SDK version does not model."""

    type: Optional[str]
    raw: Json


GenieAgentOutputItem = Union[
    GenieAgentMessageItem,
    GenieAgentReasoningItem,
    GenieAgentFunctionCallItem,
    GenieAgentFunctionCallOutputItem,
    GenieAgentMcpCallItem,
    GenieAgentElicitationItem,
    GenieAgentUnknownItem,
]

_ITEM_TYPES: Dict[str, Callable[[Json], GenieAgentOutputItem]] = {
    "message": GenieAgentMessageItem.from_dict,
    "reasoning": GenieAgentReasoningItem.from_dict,
    "function_call": GenieAgentFunctionCallItem.from_dict,
    "function_call_output": GenieAgentFunctionCallOutputItem.from_dict,
    "mcp_call": GenieAgentMcpCallItem.from_dict,
    "elicitation": GenieAgentElicitationItem.from_dict,
}


def _item_from_dict(d: Json) -> GenieAgentOutputItem:
    parse = _ITEM_TYPES.get(d.get("type"))
    if parse is None:
        return GenieAgentUnknownItem(type=d.get("type"), raw=d)
    return parse(d)


@dataclass
class GenieAgentResponseError:
    type: Optional[str] = None
    message: Optional[str] = None
    code: Optional[str] = None
    retryable: Optional[bool] = None

    @classmethod
    def from_dict(cls, d: Json) -> "GenieAgentResponseError":
        return cls(type=d.get("type"), message=d.get("message"), code=d.get("code"), retryable=d.get("retryable"))


@dataclass
class GenieAgentResponse:
    """An Agent Mode response.

    :ivar status: ``in_progress``, ``completed``, ``incomplete``, ``cancelled`` or ``failed``. ``incomplete``
        means the turn waits for the caller, see :class:`GenieAgentElicitationItem`.
    :ivar output: the items this response produced, in order.
    :ivar conversation_id: pass it to ask a follow-up.
    :ivar created_at: Unix epoch time in seconds.
    :ivar error: set when ``status`` is ``failed``.
    :ivar model: always ``genie-agent``.
    """

    id: Optional[str] = None
    status: Optional[str] = None
    output: List[GenieAgentOutputItem] = field(default_factory=list)
    conversation_id: Optional[str] = None
    created_at: Optional[float] = None
    error: Optional[GenieAgentResponseError] = None
    model: Optional[str] = None

    @property
    def output_text(self) -> str:
        """The concatenated text of all message items in the output."""
        return "".join(item.text for item in self.output if isinstance(item, GenieAgentMessageItem))

    @classmethod
    def from_dict(cls, d: Json) -> "GenieAgentResponse":
        error = d.get("error")
        return cls(
            id=d.get("id"),
            status=d.get("status"),
            output=[_item_from_dict(i) for i in d.get("output") or []],
            conversation_id=d.get("conversation_id"),
            created_at=d.get("created_at"),
            error=GenieAgentResponseError.from_dict(error) if error else None,
            model=d.get("model"),
        )


class GenieAgentResponseCreatedEvent(ResponseLifecycleEvent):
    """Sent once, when the stream opens. Carries the response and conversation IDs.

    ``response.status`` is ``in_progress`` and ``response.output`` is empty. ``sequence_number`` increases
    with every event of a stream.
    """

    response: GenieAgentResponse


class GenieAgentResponseOutputItemAddedEvent(OutputItemEvent):
    """A new output item appeared. It might still be in progress."""

    item: GenieAgentOutputItem


class GenieAgentResponseOutputItemUpdatedEvent(OutputItemEvent):
    """The content of an existing output item changed."""

    item: GenieAgentOutputItem


class GenieAgentResponseOutputItemDoneEvent(OutputItemEvent):
    """An output item reached its final state."""

    item: GenieAgentOutputItem


class GenieAgentResponseCompletedEvent(ResponseLifecycleEvent):
    """Terminal. ``response`` is the final response with all of its output items.

    Inspect ``response.status``: a cancelled response also ends with this event.
    """

    response: GenieAgentResponse


class GenieAgentResponseIncompleteEvent(ResponseLifecycleEvent):
    """Terminal. The turn waits for the caller, for example on a tool approval. ``response.status`` is ``incomplete``."""

    response: GenieAgentResponse


class GenieAgentResponseFailedEvent(ResponseLifecycleEvent):
    """Terminal. ``response.status`` is ``failed`` and ``response.error`` describes the failure."""

    response: GenieAgentResponse


GenieAgentResponseEvent = ResponseStreamEvent

_TERMINAL_EVENTS = (GenieAgentResponseCompletedEvent, GenieAgentResponseIncompleteEvent, GenieAgentResponseFailedEvent)

_PARSER = ResponseEventParser(
    lifecycle_events={
        "response.created": GenieAgentResponseCreatedEvent,
        "response.completed": GenieAgentResponseCompletedEvent,
        "response.incomplete": GenieAgentResponseIncompleteEvent,
        "response.failed": GenieAgentResponseFailedEvent,
    },
    item_events={
        "response.output_item.added": GenieAgentResponseOutputItemAddedEvent,
        "response.output_item.updated": GenieAgentResponseOutputItemUpdatedEvent,
        "response.output_item.done": GenieAgentResponseOutputItemDoneEvent,
    },
    response_from_dict=GenieAgentResponse.from_dict,
    item_from_dict=_item_from_dict,
)


class GenieAgentStreamInterruptedError(ResponseStreamInterruptedError):
    """The Agent Mode response stream broke before a terminal event.

    The agent may still be running. When ``conversation_id`` and ``response_id`` are set, read
    the outcome with ``WorkspaceClient.genie.get_message``, passing the response ID as the
    message ID; do not resend the request.
    """


class GenieAgentResponseStream(ResponseStream[GenieAgentResponse]):
    """The events of one Agent Mode response.

    Iterate to receive each :class:`ResponseStreamEvent` as the agent produces it, or call ``until_done()``
    to wait for the final :class:`GenieAgentResponse`. ``conversation_id`` and ``response_id`` are set once
    the first event arrives, and ``final_response`` once the terminal event arrives.

    Closing the stream does not cancel the response; use
    ``WorkspaceClient.genie.genie_cancel_response`` for that.
    """

    _interrupted_error = GenieAgentStreamInterruptedError


class GenieAgentInputTextParam(TypedDict):
    """The text of a user message."""

    type: Literal["input_text"]
    text: str


class GenieAgentInputMessageParam(TypedDict):
    """A user message. A request takes exactly one."""

    type: Literal["message"]
    role: Literal["user"]
    content: List[GenieAgentInputTextParam]


class _ElicitationResponseRequired(TypedDict):
    type: Literal["elicitation_response"]
    elicitation_id: str
    action: Literal["accept", "decline", "cancel"]


class GenieAgentElicitationResponseParam(_ElicitationResponseRequired, total=False):
    """The answer to a :class:`GenieAgentElicitationItem`, such as a tool approval or a connector sign-in.

    ``elicitation_id`` is the ``id`` of the item being answered. Send answers with the ``conversation_id``
    of the prompt. Only the owner of the conversation can answer.

    For a tool approval, ``accept`` runs the call and needs a ``scope``: ``once`` approves this call only,
    and ``session`` approves the tool for the rest of the conversation. ``decline`` stops the call, and
    ``cancel`` is handled as ``decline``. Answer every pending approval of the turn in one request.

    For a sign-in prompt, ``accept`` runs the question that started the prompt's turn again, and
    ``decline`` and ``cancel`` run nothing. A tool-approval answer and a sign-in answer cannot be sent in
    the same request.
    """

    scope: Literal["once", "session"]
    reason: str


GenieAgentResponseInputItemParam = Union[GenieAgentInputMessageParam, GenieAgentElicitationResponseParam]
GenieAgentResponseInputParam = List[GenieAgentResponseInputItemParam]


class GenieAgentExecutionMode(Enum):
    """The mode of an Agent Mode conversation, fixed when the conversation is created.

    ``FLASH`` favors response speed on simple tasks and must be available for the workspace.
    """

    STANDARD = "STANDARD"
    FLASH = "FLASH"


class GenieAgentsExt(GenieAgentsAPI):
    __doc__ = GenieAgentsAPI.__doc__

    def create_response(
        self,
        agent_id: str,
        input: Union[str, GenieAgentResponseInputParam],
        *,
        conversation_id: Optional[str] = None,
        execution_mode: Optional[GenieAgentExecutionMode] = None,
        enable_viz: Optional[bool] = None,
        read_timeout_seconds: Optional[float] = None,
    ) -> GenieAgentResponseStream:
        """Ask a Genie agent a question in Agent Mode and stream its response.

        **NOTE:** This API is in Beta and may change in a future release.

        The request is sent exactly once: it is never retried, because a retry would
        start a second agent run.

        The stream yields ``response.created``, then ``response.output_item.added``, ``.updated`` and
        ``.done`` events as the agent works. It ends with one terminal event: ``response.completed`` on
        success, ``response.incomplete`` when the turn waits for the caller, or ``response.failed`` on
        failure. The service ends a response after 30 minutes.

        Closing the stream does not cancel the response. To cancel it, call
        ``WorkspaceClient.genie.genie_cancel_response``.

        When the agent has MCP connectors and a user calls the API, a turn can pause on a prompt. See
        :class:`.GenieAgentElicitationItem`.

        :param agent_id: str
          The ID of the Genie agent (the same ID as the Genie space).
        :param input: str or :class:`.GenieAgentResponseInputParam`
          The question, or a list holding exactly one :class:`.GenieAgentInputMessageParam`, or one or more
          :class:`.GenieAgentElicitationResponseParam` that answer the prompts of a paused response.
        :param conversation_id: str (optional)
          Continue this conversation. Omit to start a new one. The new ID is on the
          ``response.created`` event and on the returned stream. Required when answering a prompt.
        :param execution_mode: :class:`.GenieAgentExecutionMode` (optional)
          The mode for a new conversation. ``FLASH`` favors response speed on simple tasks and must be
          available for the workspace. Omit it, or pass ``STANDARD``, for standard Agent Mode. On a
          follow-up, omit it or repeat the conversation's mode. A different mode is refused, and changing
          it requires a new conversation.
        :param enable_viz: bool (optional)
          Pass True to ask for visualizations when they are available and fit the response. Defaults to
          False on the server.
        :param read_timeout_seconds: float (optional)
          The longest wait for the next bytes of the stream. Defaults to 600 seconds.

        :returns: :class:`.GenieAgentResponseStream`, which yields the events and holds the final response.

        :raises InvalidParameterValue: ``input`` is not exactly one user message, or a prompt answer is invalid.
        :raises BadRequest: ``execution_mode`` differs from the mode the conversation was created with.
        :raises NotFound: Agent Mode is not enabled for the workspace, Flash is not available for it, or the
          agent or the conversation does not exist.
        :raises PermissionDenied: the caller lacks CAN QUERY on the agent, or answers a prompt of a
          conversation they do not own.
        :raises ResourceConflict: a response is already being generated for this conversation.
        :raises TooManyRequests: the request was rate limited.
        """
        body: Json = {"input": user_message_input(input)}
        if conversation_id is not None:
            body["conversation_id"] = conversation_id
        if execution_mode is not None:
            body["execution_mode"] = execution_mode.value
        if enable_viz is not None:
            body["enable_viz"] = enable_viz
        response = open_event_stream(
            self._api,
            "POST",
            f"/api/2.0/genie/agents/{path_segment(agent_id)}/responses",
            body=body,
            read_timeout_seconds=read_timeout_seconds,
        )
        return GenieAgentResponseStream(response, _PARSER, _TERMINAL_EVENTS)
