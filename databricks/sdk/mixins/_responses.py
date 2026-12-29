"""Building blocks shared by SDK mixins for APIs that stream OpenResponses-style events.

Such an API sends ``response.created``, ``response.output_item.*`` and one terminal
``response.*`` event over Server-Sent Events. Each API has its own response and item
types, so those are supplied by the mixin; the event envelope, the stream lifecycle and
the recovery information are the same and live here.
"""

from dataclasses import dataclass
from typing import Any, Callable, Dict, Generic, Mapping, Optional, Sequence, Type, TypeVar, Union

import requests

from databricks.sdk._sse import EventStream, ServerSentEvent, StreamInterruptedError

Json = Dict[str, Any]
ResponseT = TypeVar("ResponseT")


def user_message_input(input: Union[str, Sequence[Mapping[str, Any]]]) -> Sequence[Mapping[str, Any]]:
    """Wraps a plain question as a single user message; passes input items through."""
    if isinstance(input, str):
        return [{"type": "message", "role": "user", "content": [{"type": "input_text", "text": input}]}]
    return input


@dataclass
class ResponseLifecycleEvent:
    """Payload of an event that carries the whole response: created, or a terminal event."""

    response: Any
    sequence_number: Optional[int] = None


@dataclass
class OutputItemEvent:
    """Payload of an event that carries one output item: added, updated or done."""

    item: Any
    output_index: Optional[int] = None
    sequence_number: Optional[int] = None


@dataclass
class ResponseStreamEvent:
    """One event of a response stream.

    :ivar type: the event name on the wire, such as ``response.output_item.done``.
    :ivar data: the complete JSON payload, including fields this SDK version does not model.
    :ivar payload: the typed payload, or None for an event type this SDK version does not model.
    """

    type: str
    data: Json
    payload: Optional[Union[ResponseLifecycleEvent, OutputItemEvent]] = None


class ResponseEventParser:
    """Turns SSE frames into :class:`ResponseStreamEvent` objects for one API.

    :param lifecycle_events: wire event name to the payload class of an event carrying a response.
    :param item_events: wire event name to the payload class of an event carrying an output item.
    :param response_from_dict: builds the API's response type from JSON.
    :param item_from_dict: builds the API's output item type from JSON.
    :param control_frames: data-only frames that are not JSON and carry no event, such as ``[DONE]``.
    """

    def __init__(
        self,
        lifecycle_events: Dict[str, Type[ResponseLifecycleEvent]],
        item_events: Dict[str, Type[OutputItemEvent]],
        response_from_dict: Callable[[Json], Any],
        item_from_dict: Callable[[Json], Any],
        control_frames: tuple = (),
    ):
        self._lifecycle_events = lifecycle_events
        self._item_events = item_events
        self._response_from_dict = response_from_dict
        self._item_from_dict = item_from_dict
        self._control_frames = control_frames

    def __call__(self, frame: ServerSentEvent) -> Optional[ResponseStreamEvent]:
        if frame.data.strip() in self._control_frames:
            return None
        data = frame.json()
        kind = frame.event or data.get("type") or ""
        payload: Optional[Union[ResponseLifecycleEvent, OutputItemEvent]] = None
        if kind in self._lifecycle_events:
            payload = self._lifecycle_events[kind](
                response=self._response_from_dict(data.get("response") or {}),
                sequence_number=data.get("sequence_number"),
            )
        elif kind in self._item_events:
            payload = self._item_events[kind](
                item=self._item_from_dict(data.get("item") or {}),
                output_index=data.get("output_index"),
                sequence_number=data.get("sequence_number"),
            )
        return ResponseStreamEvent(type=kind, data=data, payload=payload)


class ResponseStreamInterruptedError(StreamInterruptedError):
    """The response stream broke before a terminal event.

    The server may still be producing the response. When ``conversation_id`` is set,
    read the outcome through the API's read methods; do not send the request again.
    """

    def __init__(self, reason: str, conversation_id: Optional[str], response_id: Optional[str]):
        super().__init__(reason)
        self.conversation_id = conversation_id
        self.response_id = response_id


class ResponseStream(EventStream[ResponseStreamEvent], Generic[ResponseT]):
    """The events of one streamed response.

    Iterate to receive events as the server produces them. Closing the stream, or
    leaving its ``with`` block, releases the connection but does not cancel the response.

    :ivar conversation_id: set once the first event carrying a response arrives.
    :ivar response_id: set once the first event carrying a response arrives.
    :ivar final_response: the response carried by the terminal event.
    """

    # Subclasses narrow these to their own types.
    _interrupted_error: Type[ResponseStreamInterruptedError] = ResponseStreamInterruptedError

    def __init__(
        self,
        response: requests.Response,
        parser: ResponseEventParser,
        terminal_events: tuple,
    ):
        self._parser = parser
        self._terminal_events = terminal_events
        self.conversation_id: Optional[str] = None
        self.response_id: Optional[str] = None
        self.final_response: Optional[ResponseT] = None
        super().__init__(response, self._record, lambda e: isinstance(e.payload, terminal_events))

    def _record(self, frame: ServerSentEvent) -> Optional[ResponseStreamEvent]:
        event = self._parser(frame)
        if event is not None and isinstance(event.payload, ResponseLifecycleEvent):
            self.conversation_id = getattr(event.payload.response, "conversation_id", None) or self.conversation_id
            self.response_id = getattr(event.payload.response, "id", None) or self.response_id
            if isinstance(event.payload, self._terminal_events):
                self.final_response = event.payload.response
        return event

    def _interrupted(self, reason: str) -> Exception:
        return self._interrupted_error(reason, self.conversation_id, self.response_id)

    def until_done(self) -> ResponseT:
        """Consumes the rest of the stream and returns the terminal response."""
        for _ in self:
            pass
        return self.final_response
