# Code generated from OpenAPI specs by Databricks SDK Generator. DO NOT EDIT.
# ruff: noqa: F811, F841
# F401 is intentionally NOT covered: `make fmt` uses `ruff check --fix-only`
# to strip the fat-import header below; ignoring F401 would defeat that.

from __future__ import annotations
from dataclasses import dataclass
from datetime import timedelta
from enum import Enum
from typing import Dict, List, Any, Iterator, Callable, Optional, BinaryIO

from google.protobuf.timestamp_pb2 import Timestamp

import time
import random
import logging

from ..errors import OperationFailed
from databricks.sdk.service._internal import (
    _enum,
    _from_dict,
    _int64,
    _repeated_dict,
    _repeated_enum,
    _timestamp,
    Wait,
)


from databricks.sdk.service import sql


_LOG = logging.getLogger("databricks.sdk")


# all definitions in this file are in alphabetical order


@dataclass
class AuthorizationDetails:
    grant_rules: Optional[List[AuthorizationDetailsGrantRule]] = None
    """Represents downscoped permission rules with specific access rights. This field is specific to
    the ``workspace_rule_set`` constraint."""

    resource_legacy_acl_path: Optional[str] = None
    """The legacy ACL path of the workspace object that the rule applies to."""

    resource_name: Optional[str] = None
    """The resource name to which the authorization rule applies. This field is specific to the
    ``workspace_rule_set`` constraint. Format: ``workspaces/{workspace_id}`` for a workspace-level
    rule, ``workspaces/{workspace_id}/dashboards/{dashboard_id}`` or
    ``workspaces/{workspace_id}/dashboards/{tree_node_id}`` for a rule on a dashboard, or
    ``workspaces/{workspace_id}/inference-endpoints/{endpoint_id}`` for a rule on a serving
    endpoint. The dashboard's access check uses the ``{tree_node_id}`` form. Pass the entries
    returned by ``GetPublishedDashboardTokenInfo`` rather than building them."""

    type: Optional[str] = None
    """The type of authorization downscoping policy. A ``workspace_rule_set`` policy defines access
    rules for a specific workspace resource."""

    def as_dict(self) -> dict:
        """Serializes the AuthorizationDetails into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.grant_rules:
            body["grant_rules"] = [v.as_dict() for v in self.grant_rules]
        if self.resource_legacy_acl_path is not None:
            body["resource_legacy_acl_path"] = self.resource_legacy_acl_path
        if self.resource_name is not None:
            body["resource_name"] = self.resource_name
        if self.type is not None:
            body["type"] = self.type
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AuthorizationDetails into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.grant_rules:
            body["grant_rules"] = self.grant_rules
        if self.resource_legacy_acl_path is not None:
            body["resource_legacy_acl_path"] = self.resource_legacy_acl_path
        if self.resource_name is not None:
            body["resource_name"] = self.resource_name
        if self.type is not None:
            body["type"] = self.type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AuthorizationDetails:
        """Deserializes the AuthorizationDetails from a dictionary."""
        return cls(
            grant_rules=_repeated_dict(d, "grant_rules", AuthorizationDetailsGrantRule),
            resource_legacy_acl_path=d.get("resource_legacy_acl_path", None),
            resource_name=d.get("resource_name", None),
            type=d.get("type", None),
        )


@dataclass
class AuthorizationDetailsGrantRule:
    permission_set: Optional[str] = None
    """The permission set that the rule grants on the resource."""

    def as_dict(self) -> dict:
        """Serializes the AuthorizationDetailsGrantRule into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.permission_set is not None:
            body["permission_set"] = self.permission_set
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AuthorizationDetailsGrantRule into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.permission_set is not None:
            body["permission_set"] = self.permission_set
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AuthorizationDetailsGrantRule:
        """Deserializes the AuthorizationDetailsGrantRule from a dictionary."""
        return cls(permission_set=d.get("permission_set", None))


@dataclass
class CronSchedule:
    quartz_cron_expression: str
    """A cron expression in Quartz syntax that defines when the schedule runs. See the `Quartz cron
    trigger tutorial
    <https://www.quartz-scheduler.org/documentation/quartz-2.3.0/tutorials/crontrigger.html>`__ for
    the syntax."""

    timezone_id: str
    """A Java timezone id. The schedule will be resolved with respect to this timezone. See `Java
    TimeZone <https://docs.oracle.com/javase/7/docs/api/java/util/TimeZone.html>`__ for details."""

    def as_dict(self) -> dict:
        """Serializes the CronSchedule into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.quartz_cron_expression is not None:
            body["quartz_cron_expression"] = self.quartz_cron_expression
        if self.timezone_id is not None:
            body["timezone_id"] = self.timezone_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CronSchedule into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.quartz_cron_expression is not None:
            body["quartz_cron_expression"] = self.quartz_cron_expression
        if self.timezone_id is not None:
            body["timezone_id"] = self.timezone_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CronSchedule:
        """Deserializes the CronSchedule from a dictionary."""
        return cls(quartz_cron_expression=d.get("quartz_cron_expression", None), timezone_id=d.get("timezone_id", None))


@dataclass
class Dashboard:
    create_time: Optional[str] = None
    """The timestamp of when the dashboard was created."""

    dashboard_id: Optional[str] = None
    """UUID identifying the dashboard."""

    display_name: Optional[str] = None
    """The display name of the dashboard. It is also the file name of the dashboard asset in the
    workspace, so it must be unique within the parent folder, cannot contain ``/``, and cannot end
    with ``.json``, ``.lvdash`` or ``.yml``. The display name must not exceed 500 characters."""

    etag: Optional[str] = None
    """The etag for the dashboard. Can be optionally provided on updates to ensure that the dashboard
    has not been modified since the last read. This field is excluded in List Dashboards responses."""

    lifecycle_state: Optional[LifecycleState] = None
    """The state of the dashboard resource. Used for tracking trashed status."""

    parent_path: Optional[str] = None
    """The workspace path of the folder containing the dashboard. Includes leading slash and no
    trailing slash. The folder must already exist; when omitted on create, the dashboard is created
    in the caller's home folder. This field is excluded in List Dashboards responses."""

    path: Optional[str] = None
    """The workspace path of the dashboard asset, including the file name. Exported dashboards always
    have the file extension ``.lvdash.json``. This field is excluded in List Dashboards responses."""

    serialized_dashboard: Optional[str] = None
    """The dashboard definition (datasets, pages and widgets) as a JSON string, in the same format as a
    dashboard file exported from the workspace (``.lvdash.json``). When omitted on create, an empty
    dashboard is created; when omitted on update, the existing definition is kept and only the other
    fields change. Use the `get dashboard API
    <https://docs.databricks.com/api/workspace/lakeview/get>`__ on an existing dashboard to see a
    complete example. This field is excluded in List Dashboards responses."""

    update_time: Optional[str] = None
    """The timestamp of when the dashboard was last updated by the user. This field is excluded in List
    Dashboards responses."""

    warehouse_id: Optional[str] = None
    """The warehouse ID used to run the dashboard."""

    def as_dict(self) -> dict:
        """Serializes the Dashboard into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.dashboard_id is not None:
            body["dashboard_id"] = self.dashboard_id
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.etag is not None:
            body["etag"] = self.etag
        if self.lifecycle_state is not None:
            body["lifecycle_state"] = self.lifecycle_state.value
        if self.parent_path is not None:
            body["parent_path"] = self.parent_path
        if self.path is not None:
            body["path"] = self.path
        if self.serialized_dashboard is not None:
            body["serialized_dashboard"] = self.serialized_dashboard
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.warehouse_id is not None:
            body["warehouse_id"] = self.warehouse_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Dashboard into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.dashboard_id is not None:
            body["dashboard_id"] = self.dashboard_id
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.etag is not None:
            body["etag"] = self.etag
        if self.lifecycle_state is not None:
            body["lifecycle_state"] = self.lifecycle_state
        if self.parent_path is not None:
            body["parent_path"] = self.parent_path
        if self.path is not None:
            body["path"] = self.path
        if self.serialized_dashboard is not None:
            body["serialized_dashboard"] = self.serialized_dashboard
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.warehouse_id is not None:
            body["warehouse_id"] = self.warehouse_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Dashboard:
        """Deserializes the Dashboard from a dictionary."""
        return cls(
            create_time=d.get("create_time", None),
            dashboard_id=d.get("dashboard_id", None),
            display_name=d.get("display_name", None),
            etag=d.get("etag", None),
            lifecycle_state=_enum(d, "lifecycle_state", LifecycleState),
            parent_path=d.get("parent_path", None),
            path=d.get("path", None),
            serialized_dashboard=d.get("serialized_dashboard", None),
            update_time=d.get("update_time", None),
            warehouse_id=d.get("warehouse_id", None),
        )


class DashboardView(Enum):
    DASHBOARD_VIEW_BASIC = "DASHBOARD_VIEW_BASIC"


@dataclass
class DownloadMessageAttachmentVisualizationResponse:
    contents: Optional[BinaryIO] = None

    def as_dict(self) -> dict:
        """Serializes the DownloadMessageAttachmentVisualizationResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.contents:
            body["contents"] = self.contents
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DownloadMessageAttachmentVisualizationResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.contents:
            body["contents"] = self.contents
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DownloadMessageAttachmentVisualizationResponse:
        """Deserializes the DownloadMessageAttachmentVisualizationResponse from a dictionary."""
        return cls(contents=d.get("contents", None))


class EvaluationStatusType(Enum):
    DONE = "DONE"
    EVALUATION_CANCELLED = "EVALUATION_CANCELLED"
    EVALUATION_FAILED = "EVALUATION_FAILED"
    EVALUATION_TIMEOUT = "EVALUATION_TIMEOUT"
    NOT_STARTED = "NOT_STARTED"
    RUNNING = "RUNNING"


@dataclass
class GenieAttachment:
    """One part of Genie's response to a message. Exactly one of the attachment fields is set."""

    attachment_id: Optional[str] = None
    """The ID of the attachment. The attachment query-result, execute-query, download, and
    visualization endpoints take this ID."""

    query: Optional[GenieQueryAttachment] = None
    """Query Attachment if Genie responds with a SQL query"""

    suggested_questions: Optional[GenieSuggestedQuestionsAttachment] = None
    """Follow-up questions suggested by Genie"""

    text: Optional[TextAttachment] = None
    """Text Attachment if Genie responds with text This also contains the final summary when available."""

    viz: Optional[GenieVizAttachment] = None
    """Visualization generated by Genie, if requested via ``enable_visualization``"""

    def as_dict(self) -> dict:
        """Serializes the GenieAttachment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.attachment_id is not None:
            body["attachment_id"] = self.attachment_id
        if self.query:
            body["query"] = self.query.as_dict()
        if self.suggested_questions:
            body["suggested_questions"] = self.suggested_questions.as_dict()
        if self.text:
            body["text"] = self.text.as_dict()
        if self.viz:
            body["viz"] = self.viz.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieAttachment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.attachment_id is not None:
            body["attachment_id"] = self.attachment_id
        if self.query:
            body["query"] = self.query
        if self.suggested_questions:
            body["suggested_questions"] = self.suggested_questions
        if self.text:
            body["text"] = self.text
        if self.viz:
            body["viz"] = self.viz
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieAttachment:
        """Deserializes the GenieAttachment from a dictionary."""
        return cls(
            attachment_id=d.get("attachment_id", None),
            query=_from_dict(d, "query", GenieQueryAttachment),
            suggested_questions=_from_dict(d, "suggested_questions", GenieSuggestedQuestionsAttachment),
            text=_from_dict(d, "text", TextAttachment),
            viz=_from_dict(d, "viz", GenieVizAttachment),
        )


@dataclass
class GenieConversation:
    """A Genie conversation. Use chat-mode message endpoints for classic chats and agent-mode response
    and item endpoints for agent conversations. Conversation management, feedback, comments, and
    attachment operations support both modes."""

    space_id: str
    """Genie space ID"""

    title: str
    """Title of the conversation. Genie sets it to the text of the first message, truncated to 255
    characters."""

    conversation_id: str
    """Conversation ID"""

    created_timestamp: Optional[int] = None
    """Time when the conversation was created, in milliseconds since the Unix epoch."""

    id: Optional[str] = None
    """Conversation ID. Legacy identifier, use conversation_id instead"""

    last_updated_timestamp: Optional[int] = None
    """Time when the conversation was last updated, in milliseconds since the Unix epoch."""

    user_id: Optional[int] = None
    """ID of the user who created the conversation"""

    def as_dict(self) -> dict:
        """Serializes the GenieConversation into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.conversation_id is not None:
            body["conversation_id"] = self.conversation_id
        if self.created_timestamp is not None:
            body["created_timestamp"] = self.created_timestamp
        if self.id is not None:
            body["id"] = self.id
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.space_id is not None:
            body["space_id"] = self.space_id
        if self.title is not None:
            body["title"] = self.title
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieConversation into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.conversation_id is not None:
            body["conversation_id"] = self.conversation_id
        if self.created_timestamp is not None:
            body["created_timestamp"] = self.created_timestamp
        if self.id is not None:
            body["id"] = self.id
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.space_id is not None:
            body["space_id"] = self.space_id
        if self.title is not None:
            body["title"] = self.title
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieConversation:
        """Deserializes the GenieConversation from a dictionary."""
        return cls(
            conversation_id=d.get("conversation_id", None),
            created_timestamp=_int64(d, "created_timestamp"),
            id=d.get("id", None),
            last_updated_timestamp=_int64(d, "last_updated_timestamp"),
            space_id=d.get("space_id", None),
            title=d.get("title", None),
            user_id=d.get("user_id", None),
        )


@dataclass
class GenieConversationSummary:
    """A summary of a conversation, as returned when listing the conversations in a space."""

    conversation_id: str
    """The ID of the conversation."""

    agent_type: Optional[GenieConversationType] = None
    """Whether this is a classic chat or an agent-mode conversation. Allows callers to route message
    retrieval (chat vs. agent endpoint) without an extra lookup."""

    created_timestamp: Optional[int] = None
    """Time when the conversation was created, in milliseconds since the Unix epoch."""

    title: Optional[str] = None
    """The title of the conversation."""

    def as_dict(self) -> dict:
        """Serializes the GenieConversationSummary into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.agent_type is not None:
            body["agent_type"] = self.agent_type.value
        if self.conversation_id is not None:
            body["conversation_id"] = self.conversation_id
        if self.created_timestamp is not None:
            body["created_timestamp"] = self.created_timestamp
        if self.title is not None:
            body["title"] = self.title
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieConversationSummary into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.agent_type is not None:
            body["agent_type"] = self.agent_type
        if self.conversation_id is not None:
            body["conversation_id"] = self.conversation_id
        if self.created_timestamp is not None:
            body["created_timestamp"] = self.created_timestamp
        if self.title is not None:
            body["title"] = self.title
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieConversationSummary:
        """Deserializes the GenieConversationSummary from a dictionary."""
        return cls(
            agent_type=_enum(d, "agent_type", GenieConversationType),
            conversation_id=d.get("conversation_id", None),
            created_timestamp=_int64(d, "created_timestamp"),
            title=d.get("title", None),
        )


class GenieConversationType(Enum):
    """The type of a Genie conversation. Distinguishes an agent-mode conversation from a classic chat
    conversation so callers can route message retrieval accordingly without a per-conversation
    lookup."""

    GENIE_CONVERSATION_TYPE_AGENT = "GENIE_CONVERSATION_TYPE_AGENT"
    GENIE_CONVERSATION_TYPE_CHAT = "GENIE_CONVERSATION_TYPE_CHAT"


class GenieEvalAssessment(Enum):
    BAD = "BAD"
    GOOD = "GOOD"
    NEEDS_REVIEW = "NEEDS_REVIEW"


class GenieEvalExecutionMode(Enum):
    """The mode Genie uses to answer the benchmark questions in an evaluation run."""

    GENIE_EVAL_EXECUTION_MODE_AGENT = "GENIE_EVAL_EXECUTION_MODE_AGENT"
    GENIE_EVAL_EXECUTION_MODE_CHAT = "GENIE_EVAL_EXECUTION_MODE_CHAT"
    GENIE_EVAL_EXECUTION_MODE_FLASH = "GENIE_EVAL_EXECUTION_MODE_FLASH"


@dataclass
class GenieEvalResponse:
    response: Optional[str] = None
    """The SQL statement when ``response_type`` is SQL, or the text answer when it is TEXT."""

    response_type: Optional[GenieEvalResponseType] = None
    """Whether this entry is a SQL statement or a text answer."""

    sql_execution_result: Optional[sql.StatementResponse] = None
    """Result of running the SQL statement. Only set when ``response_type`` is SQL. Has the structure
    of a `Statement Execution API response
    <https://docs.databricks.com/api/statement-execution/v1/get-statement-result>`__."""

    def as_dict(self) -> dict:
        """Serializes the GenieEvalResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.response is not None:
            body["response"] = self.response
        if self.response_type is not None:
            body["response_type"] = self.response_type.value
        if self.sql_execution_result:
            body["sql_execution_result"] = self.sql_execution_result.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieEvalResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.response is not None:
            body["response"] = self.response
        if self.response_type is not None:
            body["response_type"] = self.response_type
        if self.sql_execution_result:
            body["sql_execution_result"] = self.sql_execution_result
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieEvalResponse:
        """Deserializes the GenieEvalResponse from a dictionary."""
        return cls(
            response=d.get("response", None),
            response_type=_enum(d, "response_type", GenieEvalResponseType),
            sql_execution_result=_from_dict(d, "sql_execution_result", sql.StatementResponse),
        )


class GenieEvalResponseType(Enum):
    SQL = "SQL"
    TEXT = "TEXT"


@dataclass
class GenieEvalResult:
    """Summary of an evaluation result. Get the result details for its assessment and responses."""

    result_id: str
    """Unique identifier for this evaluation result."""

    space_id: str
    """The ID of the space the evaluation result belongs to."""

    benchmark_question_id: str
    """The ID of the benchmark question that was evaluated."""

    benchmark_answer: Optional[str] = None
    """The benchmark SQL when the run started. Empty when the benchmark has no SQL answer."""

    created_by_user: Optional[int] = None
    """ID of the user who started the run."""

    question: Optional[str] = None
    """The benchmark question's text when the run started."""

    status: Optional[EvaluationStatusType] = None
    """Status of this result. NOT_STARTED and RUNNING mean the question has not finished. DONE means
    Genie answered and the response was assessed. EVALUATION_FAILED means Genie could not answer or
    the benchmark SQL could not run. EVALUATION_CANCELLED and EVALUATION_TIMEOUT mean the run was
    cancelled or its background job stopped before this question finished."""

    def as_dict(self) -> dict:
        """Serializes the GenieEvalResult into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.benchmark_answer is not None:
            body["benchmark_answer"] = self.benchmark_answer
        if self.benchmark_question_id is not None:
            body["benchmark_question_id"] = self.benchmark_question_id
        if self.created_by_user is not None:
            body["created_by_user"] = self.created_by_user
        if self.question is not None:
            body["question"] = self.question
        if self.result_id is not None:
            body["result_id"] = self.result_id
        if self.space_id is not None:
            body["space_id"] = self.space_id
        if self.status is not None:
            body["status"] = self.status.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieEvalResult into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.benchmark_answer is not None:
            body["benchmark_answer"] = self.benchmark_answer
        if self.benchmark_question_id is not None:
            body["benchmark_question_id"] = self.benchmark_question_id
        if self.created_by_user is not None:
            body["created_by_user"] = self.created_by_user
        if self.question is not None:
            body["question"] = self.question
        if self.result_id is not None:
            body["result_id"] = self.result_id
        if self.space_id is not None:
            body["space_id"] = self.space_id
        if self.status is not None:
            body["status"] = self.status
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieEvalResult:
        """Deserializes the GenieEvalResult from a dictionary."""
        return cls(
            benchmark_answer=d.get("benchmark_answer", None),
            benchmark_question_id=d.get("benchmark_question_id", None),
            created_by_user=_int64(d, "created_by_user"),
            question=d.get("question", None),
            result_id=d.get("result_id", None),
            space_id=d.get("space_id", None),
            status=_enum(d, "status", EvaluationStatusType),
        )


@dataclass
class GenieEvalResultDetails:
    """Details of an evaluation result."""

    result_id: str
    """The unique identifier for the evaluation result."""

    space_id: str
    """The ID of the space the evaluation result belongs to."""

    benchmark_question_id: str
    """The ID of the benchmark question that was evaluated."""

    actual_response: Optional[List[GenieEvalResponse]] = None
    """Genie's response. In chat mode, it contains a SQL entry with the generated statement and its
    result and/or a TEXT entry with Genie's text answer. In Agent mode and Flash, it contains a TEXT
    entry with Genie's final answer, or the SQL entry when there is no text answer. It is empty when
    Genie produced no response."""

    assessment: Optional[GenieEvalAssessment] = None
    """Assessment of Genie's response against the expected answer: GOOD, BAD, or NEEDS_REVIEW when a
    person should review it. Only meaningful once the status is DONE."""

    assessment_reasons: Optional[List[ScoreReason]] = None
    """Reasons Genie's response may be incorrect.
    
    Deterministic values (compared against the ground truth result):
    
    - EMPTY_RESULT: Genie's generated SQL results were empty for this benchmark question.
    - RESULT_MISSING_ROWS: Genie's generated SQL response is missing rows from the provided ground
      truth SQL.
    - RESULT_EXTRA_ROWS: Genie's generated SQL response has more rows than the provided ground truth
      SQL.
    - RESULT_MISSING_COLUMNS: Genie's generated SQL response is missing columns from the provided
      ground truth SQL.
    - RESULT_EXTRA_COLUMNS: Genie's generated SQL response has more columns than the provided ground
      truth SQL.
    - SINGLE_CELL_DIFFERENCE: Single value result was produced but differs from ground truth result.
    - EMPTY_GOOD_SQL: The benchmark SQL returned an empty result.
    - COLUMN_TYPE_DIFFERENCE: The values between the results match but the column type is different.
    
    LLM judge ratings explain the factors driving BAD results:
    
    - LLM_JUDGE_MISSING_OR_INCORRECT_FILTER: Genie's generated SQL is missing a WHERE clause
      condition or has incorrect filter logic that excludes/includes wrong data.
    - LLM_JUDGE_INCOMPLETE_OR_PARTIAL_OUTPUT: Genie's generated SQL returns only some of the
      requested data or columns, missing parts of what the ground truth SQL returns.
    - LLM_JUDGE_MISINTERPRETATION_OF_USER_REQUEST: Genie's generated SQL fundamentally
      misunderstands what the user is asking for, addressing the wrong question or goal.
    - LLM_JUDGE_INSTRUCTION_COMPLIANCE_OR_MISSING_BUSINESS_LOGIC: Genie's generated SQL fails to
      apply specified instructions or business logic that should be followed.
    - LLM_JUDGE_INCORRECT_METRIC_CALCULATION: Genie's generated SQL uses incorrect logic or makes
      wrong assumptions when calculating metrics.
    - LLM_JUDGE_INCORRECT_TABLE_OR_FIELD_USAGE: Genie's generated SQL references wrong tables,
      columns, or uses fields that don't match the ground truth SQL's intent.
    - LLM_JUDGE_INCORRECT_FUNCTION_USAGE: Genie's generated SQL uses SQL functions incorrectly or
      inappropriately (wrong parameters, wrong function for the task, etc.).
    - LLM_JUDGE_MISSING_OR_INCORRECT_JOIN: Genie's generated SQL is missing necessary joins between
      tables or has incorrect join conditions/types that produce wrong results.
    - LLM_JUDGE_MISSING_OR_INCORRECT_AGGREGATION: Genie's generated SQL is missing GROUP BY clauses
      or has incorrect grouping that doesn't match the requested aggregation level.
    - LLM_JUDGE_FORMATTING_ERROR: Genie's generated SQL output has incorrect formatting, ordering
      (ORDER BY), or presentation issues that don't match expectations.
    - LLM_JUDGE_OTHER: LLM judge identified an error that doesn't fall into other categories.
    
    Deprecated LLM judge values (kept for backward compatibility, do not use):
    
    - LLM_JUDGE_MISSING_JOIN (deprecated)
    - LLM_JUDGE_WRONG_FILTER (deprecated)
    - LLM_JUDGE_WRONG_AGGREGATION (deprecated)
    - LLM_JUDGE_WRONG_COLUMNS (deprecated)
    - LLM_JUDGE_SYNTAX_ERROR (deprecated)
    - LLM_JUDGE_SEMANTIC_ERROR (deprecated)"""

    conversation_id: Optional[str] = None
    """The conversation Genie answered the question in, for reading the full response: list its
    messages in chat mode, or its conversation items in Agent mode and Flash."""

    eval_run_status: Optional[EvaluationStatusType] = None
    """Status of this result, not of the whole run. Once DONE, the response and automatic assessment
    are complete. In chat mode, LLM judge reasons can still be added shortly after, and a user can
    change the assessment manually."""

    evaluation_note: Optional[str] = None
    """The benchmark's guidance for assessing a response, such as what a correct answer contains. Not
    set when the benchmark has no evaluation note."""

    expected_response: Optional[List[GenieEvalResponse]] = None
    """The benchmark's expected answer: one SQL entry with the benchmark SQL and its result. Empty when
    the benchmark has no SQL answer."""

    llm_judge_reasoning: Optional[str] = None
    """The LLM judge's explanation of its verdict. In Agent mode and Flash the verdict sets the
    assessment. In chat mode it is advisory and does not change the assessment, and it can be added
    shortly after the result is DONE. A manual assessment does not change it."""

    manual_assessment: Optional[bool] = None
    """Whether a user set the assessment manually. A manual assessment replaces the automatic one and
    clears ``assessment_reasons``."""

    def as_dict(self) -> dict:
        """Serializes the GenieEvalResultDetails into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.actual_response:
            body["actual_response"] = [v.as_dict() for v in self.actual_response]
        if self.assessment is not None:
            body["assessment"] = self.assessment.value
        if self.assessment_reasons:
            body["assessment_reasons"] = [v.value for v in self.assessment_reasons]
        if self.benchmark_question_id is not None:
            body["benchmark_question_id"] = self.benchmark_question_id
        if self.conversation_id is not None:
            body["conversation_id"] = self.conversation_id
        if self.eval_run_status is not None:
            body["eval_run_status"] = self.eval_run_status.value
        if self.evaluation_note is not None:
            body["evaluation_note"] = self.evaluation_note
        if self.expected_response:
            body["expected_response"] = [v.as_dict() for v in self.expected_response]
        if self.llm_judge_reasoning is not None:
            body["llm_judge_reasoning"] = self.llm_judge_reasoning
        if self.manual_assessment is not None:
            body["manual_assessment"] = self.manual_assessment
        if self.result_id is not None:
            body["result_id"] = self.result_id
        if self.space_id is not None:
            body["space_id"] = self.space_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieEvalResultDetails into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.actual_response:
            body["actual_response"] = self.actual_response
        if self.assessment is not None:
            body["assessment"] = self.assessment
        if self.assessment_reasons:
            body["assessment_reasons"] = self.assessment_reasons
        if self.benchmark_question_id is not None:
            body["benchmark_question_id"] = self.benchmark_question_id
        if self.conversation_id is not None:
            body["conversation_id"] = self.conversation_id
        if self.eval_run_status is not None:
            body["eval_run_status"] = self.eval_run_status
        if self.evaluation_note is not None:
            body["evaluation_note"] = self.evaluation_note
        if self.expected_response:
            body["expected_response"] = self.expected_response
        if self.llm_judge_reasoning is not None:
            body["llm_judge_reasoning"] = self.llm_judge_reasoning
        if self.manual_assessment is not None:
            body["manual_assessment"] = self.manual_assessment
        if self.result_id is not None:
            body["result_id"] = self.result_id
        if self.space_id is not None:
            body["space_id"] = self.space_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieEvalResultDetails:
        """Deserializes the GenieEvalResultDetails from a dictionary."""
        return cls(
            actual_response=_repeated_dict(d, "actual_response", GenieEvalResponse),
            assessment=_enum(d, "assessment", GenieEvalAssessment),
            assessment_reasons=_repeated_enum(d, "assessment_reasons", ScoreReason),
            benchmark_question_id=d.get("benchmark_question_id", None),
            conversation_id=d.get("conversation_id", None),
            eval_run_status=_enum(d, "eval_run_status", EvaluationStatusType),
            evaluation_note=d.get("evaluation_note", None),
            expected_response=_repeated_dict(d, "expected_response", GenieEvalResponse),
            llm_judge_reasoning=d.get("llm_judge_reasoning", None),
            manual_assessment=d.get("manual_assessment", None),
            result_id=d.get("result_id", None),
            space_id=d.get("space_id", None),
        )


@dataclass
class GenieEvalRunResponse:
    """A benchmark evaluation run, which records one evaluation result per benchmark question. Poll the
    run until its status is terminal, then list its results. All evaluation run methods require CAN
    EDIT permission on the Agent."""

    eval_run_id: str
    """The unique identifier for the evaluation run."""

    created_timestamp: Optional[int] = None
    """Timestamp when the run was created, in milliseconds since the epoch."""

    eval_run_status: Optional[EvaluationStatusType] = None
    """Status of the run, derived from its results. The run is RUNNING while any question has not
    finished, and DONE once every question has finished, whether it was assessed or failed.
    EVALUATION_CANCELLED means the run was cancelled, and EVALUATION_TIMEOUT means its background
    job stopped, before every question finished. DONE, EVALUATION_CANCELLED and EVALUATION_TIMEOUT
    are terminal. NOT_STARTED and EVALUATION_FAILED appear only on results."""

    execution_mode: Optional[GenieEvalExecutionMode] = None
    """The mode Genie used to answer the benchmark questions."""

    last_updated_timestamp: Optional[int] = None
    """Timestamp when the run was last updated, in milliseconds since the epoch."""

    num_correct: Optional[int] = None
    """Number of questions whose result is assessed GOOD, including results assessed manually."""

    num_done: Optional[int] = None
    """Number of finished questions, whether assessed (DONE) or failed (EVALUATION_FAILED). Cancelled
    and timed-out questions are not counted."""

    num_needs_review: Optional[int] = None
    """Number of finished questions assessed NEEDS_REVIEW and not yet reviewed manually."""

    num_questions: Optional[int] = None
    """Number of questions in the run."""

    run_by_user: Optional[int] = None
    """ID of the user who started the run."""

    def as_dict(self) -> dict:
        """Serializes the GenieEvalRunResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.created_timestamp is not None:
            body["created_timestamp"] = self.created_timestamp
        if self.eval_run_id is not None:
            body["eval_run_id"] = self.eval_run_id
        if self.eval_run_status is not None:
            body["eval_run_status"] = self.eval_run_status.value
        if self.execution_mode is not None:
            body["execution_mode"] = self.execution_mode.value
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.num_correct is not None:
            body["num_correct"] = self.num_correct
        if self.num_done is not None:
            body["num_done"] = self.num_done
        if self.num_needs_review is not None:
            body["num_needs_review"] = self.num_needs_review
        if self.num_questions is not None:
            body["num_questions"] = self.num_questions
        if self.run_by_user is not None:
            body["run_by_user"] = self.run_by_user
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieEvalRunResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.created_timestamp is not None:
            body["created_timestamp"] = self.created_timestamp
        if self.eval_run_id is not None:
            body["eval_run_id"] = self.eval_run_id
        if self.eval_run_status is not None:
            body["eval_run_status"] = self.eval_run_status
        if self.execution_mode is not None:
            body["execution_mode"] = self.execution_mode
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.num_correct is not None:
            body["num_correct"] = self.num_correct
        if self.num_done is not None:
            body["num_done"] = self.num_done
        if self.num_needs_review is not None:
            body["num_needs_review"] = self.num_needs_review
        if self.num_questions is not None:
            body["num_questions"] = self.num_questions
        if self.run_by_user is not None:
            body["run_by_user"] = self.run_by_user
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieEvalRunResponse:
        """Deserializes the GenieEvalRunResponse from a dictionary."""
        return cls(
            created_timestamp=_int64(d, "created_timestamp"),
            eval_run_id=d.get("eval_run_id", None),
            eval_run_status=_enum(d, "eval_run_status", EvaluationStatusType),
            execution_mode=_enum(d, "execution_mode", GenieEvalExecutionMode),
            last_updated_timestamp=_int64(d, "last_updated_timestamp"),
            num_correct=_int64(d, "num_correct"),
            num_done=_int64(d, "num_done"),
            num_needs_review=_int64(d, "num_needs_review"),
            num_questions=_int64(d, "num_questions"),
            run_by_user=_int64(d, "run_by_user"),
        )


@dataclass
class GenieFeedback:
    """Feedback containing rating and optional comment"""

    comment: Optional[str] = None
    """Optional feedback comment text"""

    rating: Optional[GenieFeedbackRating] = None
    """The feedback rating"""

    def as_dict(self) -> dict:
        """Serializes the GenieFeedback into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.rating is not None:
            body["rating"] = self.rating.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieFeedback into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.rating is not None:
            body["rating"] = self.rating
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieFeedback:
        """Deserializes the GenieFeedback from a dictionary."""
        return cls(comment=d.get("comment", None), rating=_enum(d, "rating", GenieFeedbackRating))


class GenieFeedbackRating(Enum):
    """Feedback rating for Genie messages"""

    NEGATIVE = "NEGATIVE"
    NONE = "NONE"
    POSITIVE = "POSITIVE"


@dataclass
class GenieGenerateDownloadFullQueryResultResponse:
    download_id: Optional[str] = None
    """Download ID. Use this ID to track the download request in subsequent polling calls"""

    download_id_signature: Optional[str] = None
    """JWT signature for the download_id to ensure secure access to query results"""

    def as_dict(self) -> dict:
        """Serializes the GenieGenerateDownloadFullQueryResultResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.download_id is not None:
            body["download_id"] = self.download_id
        if self.download_id_signature is not None:
            body["download_id_signature"] = self.download_id_signature
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieGenerateDownloadFullQueryResultResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.download_id is not None:
            body["download_id"] = self.download_id
        if self.download_id_signature is not None:
            body["download_id_signature"] = self.download_id_signature
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieGenerateDownloadFullQueryResultResponse:
        """Deserializes the GenieGenerateDownloadFullQueryResultResponse from a dictionary."""
        return cls(download_id=d.get("download_id", None), download_id_signature=d.get("download_id_signature", None))


@dataclass
class GenieGetDownloadFullQueryResultResponse:
    statement_response: Optional[sql.StatementResponse] = None
    """SQL Statement Execution response. See [Get status, manifest, and result first
    chunk](:method:statementexecution/getstatement) for more details."""

    def as_dict(self) -> dict:
        """Serializes the GenieGetDownloadFullQueryResultResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.statement_response:
            body["statement_response"] = self.statement_response.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieGetDownloadFullQueryResultResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.statement_response:
            body["statement_response"] = self.statement_response
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieGetDownloadFullQueryResultResponse:
        """Deserializes the GenieGetDownloadFullQueryResultResponse from a dictionary."""
        return cls(statement_response=_from_dict(d, "statement_response", sql.StatementResponse))


@dataclass
class GenieGetMessageQueryResultResponse:
    statement_response: Optional[sql.StatementResponse] = None
    """SQL Statement Execution response. See [Get status, manifest, and result first
    chunk](:method:statementexecution/getstatement) for more details."""

    def as_dict(self) -> dict:
        """Serializes the GenieGetMessageQueryResultResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.statement_response:
            body["statement_response"] = self.statement_response.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieGetMessageQueryResultResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.statement_response:
            body["statement_response"] = self.statement_response
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieGetMessageQueryResultResponse:
        """Deserializes the GenieGetMessageQueryResultResponse from a dictionary."""
        return cls(statement_response=_from_dict(d, "statement_response", sql.StatementResponse))


@dataclass
class GenieListConversationCommentsResponse:
    comments: Optional[List[GenieMessageComment]] = None
    """List of comments in the conversation."""

    next_page_token: Optional[str] = None
    """Token to get the next page of results."""

    def as_dict(self) -> dict:
        """Serializes the GenieListConversationCommentsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.comments:
            body["comments"] = [v.as_dict() for v in self.comments]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieListConversationCommentsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.comments:
            body["comments"] = self.comments
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieListConversationCommentsResponse:
        """Deserializes the GenieListConversationCommentsResponse from a dictionary."""
        return cls(
            comments=_repeated_dict(d, "comments", GenieMessageComment), next_page_token=d.get("next_page_token", None)
        )


@dataclass
class GenieListConversationMessagesResponse:
    messages: Optional[List[GenieMessage]] = None
    """List of messages in the conversation."""

    next_page_token: Optional[str] = None
    """The token to use for retrieving the next page of results."""

    def as_dict(self) -> dict:
        """Serializes the GenieListConversationMessagesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.messages:
            body["messages"] = [v.as_dict() for v in self.messages]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieListConversationMessagesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.messages:
            body["messages"] = self.messages
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieListConversationMessagesResponse:
        """Deserializes the GenieListConversationMessagesResponse from a dictionary."""
        return cls(messages=_repeated_dict(d, "messages", GenieMessage), next_page_token=d.get("next_page_token", None))


@dataclass
class GenieListConversationsResponse:
    conversations: Optional[List[GenieConversationSummary]] = None
    """List of conversations in the Genie space"""

    next_page_token: Optional[str] = None
    """Token to get the next page of results"""

    def as_dict(self) -> dict:
        """Serializes the GenieListConversationsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.conversations:
            body["conversations"] = [v.as_dict() for v in self.conversations]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieListConversationsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.conversations:
            body["conversations"] = self.conversations
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieListConversationsResponse:
        """Deserializes the GenieListConversationsResponse from a dictionary."""
        return cls(
            conversations=_repeated_dict(d, "conversations", GenieConversationSummary),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class GenieListEvalResultsResponse:
    eval_results: Optional[List[GenieEvalResult]] = None
    """The run's evaluation results."""

    next_page_token: Optional[str] = None
    """The token to use for retrieving the next page of results."""

    def as_dict(self) -> dict:
        """Serializes the GenieListEvalResultsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.eval_results:
            body["eval_results"] = [v.as_dict() for v in self.eval_results]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieListEvalResultsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.eval_results:
            body["eval_results"] = self.eval_results
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieListEvalResultsResponse:
        """Deserializes the GenieListEvalResultsResponse from a dictionary."""
        return cls(
            eval_results=_repeated_dict(d, "eval_results", GenieEvalResult),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class GenieListEvalRunsResponse:
    eval_runs: Optional[List[GenieEvalRunResponse]] = None
    """List of evaluation runs for a space on provided page token and page size"""

    next_page_token: Optional[str] = None
    """The token to use for retrieving the next page of results."""

    def as_dict(self) -> dict:
        """Serializes the GenieListEvalRunsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.eval_runs:
            body["eval_runs"] = [v.as_dict() for v in self.eval_runs]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieListEvalRunsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.eval_runs:
            body["eval_runs"] = self.eval_runs
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieListEvalRunsResponse:
        """Deserializes the GenieListEvalRunsResponse from a dictionary."""
        return cls(
            eval_runs=_repeated_dict(d, "eval_runs", GenieEvalRunResponse),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class GenieListMessageCommentsResponse:
    comments: Optional[List[GenieMessageComment]] = None
    """List of comments on the message."""

    next_page_token: Optional[str] = None
    """Token to get the next page of results."""

    def as_dict(self) -> dict:
        """Serializes the GenieListMessageCommentsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.comments:
            body["comments"] = [v.as_dict() for v in self.comments]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieListMessageCommentsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.comments:
            body["comments"] = self.comments
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieListMessageCommentsResponse:
        """Deserializes the GenieListMessageCommentsResponse from a dictionary."""
        return cls(
            comments=_repeated_dict(d, "comments", GenieMessageComment), next_page_token=d.get("next_page_token", None)
        )


@dataclass
class GenieListSpacesResponse:
    next_page_token: Optional[str] = None
    """Token to get the next page of results"""

    spaces: Optional[List[GenieSpace]] = None
    """List of Genie spaces"""

    def as_dict(self) -> dict:
        """Serializes the GenieListSpacesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.spaces:
            body["spaces"] = [v.as_dict() for v in self.spaces]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieListSpacesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.spaces:
            body["spaces"] = self.spaces
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieListSpacesResponse:
        """Deserializes the GenieListSpacesResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), spaces=_repeated_dict(d, "spaces", GenieSpace))


@dataclass
class GenieMessage:
    space_id: str
    """Genie space ID"""

    conversation_id: str
    """Conversation ID"""

    content: str
    """User message content"""

    message_id: str
    """Message ID"""

    attachments: Optional[List[GenieAttachment]] = None
    """Genie's response to the message. Each attachment holds one part of the response, such as a text
    answer or a SQL query."""

    created_timestamp: Optional[int] = None
    """Time when the message was created, in milliseconds since the Unix epoch."""

    error: Optional[MessageError] = None
    """Error message if Genie failed to respond to the message"""

    feedback: Optional[GenieFeedback] = None
    """User feedback for the message if provided"""

    id: Optional[str] = None
    """Message ID. Legacy identifier, use message_id instead"""

    last_updated_timestamp: Optional[int] = None
    """Time when the message was last updated, in milliseconds since the Unix epoch."""

    query_result: Optional[Result] = None
    """The result of SQL query if the message includes a query attachment. Deprecated. Use
    ``query_result_metadata`` in ``GenieQueryAttachment`` instead."""

    status: Optional[MessageStatus] = None

    user_id: Optional[int] = None
    """ID of the user who created the message"""

    def as_dict(self) -> dict:
        """Serializes the GenieMessage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.attachments:
            body["attachments"] = [v.as_dict() for v in self.attachments]
        if self.content is not None:
            body["content"] = self.content
        if self.conversation_id is not None:
            body["conversation_id"] = self.conversation_id
        if self.created_timestamp is not None:
            body["created_timestamp"] = self.created_timestamp
        if self.error:
            body["error"] = self.error.as_dict()
        if self.feedback:
            body["feedback"] = self.feedback.as_dict()
        if self.id is not None:
            body["id"] = self.id
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.message_id is not None:
            body["message_id"] = self.message_id
        if self.query_result:
            body["query_result"] = self.query_result.as_dict()
        if self.space_id is not None:
            body["space_id"] = self.space_id
        if self.status is not None:
            body["status"] = self.status.value
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieMessage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.attachments:
            body["attachments"] = self.attachments
        if self.content is not None:
            body["content"] = self.content
        if self.conversation_id is not None:
            body["conversation_id"] = self.conversation_id
        if self.created_timestamp is not None:
            body["created_timestamp"] = self.created_timestamp
        if self.error:
            body["error"] = self.error
        if self.feedback:
            body["feedback"] = self.feedback
        if self.id is not None:
            body["id"] = self.id
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.message_id is not None:
            body["message_id"] = self.message_id
        if self.query_result:
            body["query_result"] = self.query_result
        if self.space_id is not None:
            body["space_id"] = self.space_id
        if self.status is not None:
            body["status"] = self.status
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieMessage:
        """Deserializes the GenieMessage from a dictionary."""
        return cls(
            attachments=_repeated_dict(d, "attachments", GenieAttachment),
            content=d.get("content", None),
            conversation_id=d.get("conversation_id", None),
            created_timestamp=_int64(d, "created_timestamp"),
            error=_from_dict(d, "error", MessageError),
            feedback=_from_dict(d, "feedback", GenieFeedback),
            id=d.get("id", None),
            last_updated_timestamp=_int64(d, "last_updated_timestamp"),
            message_id=d.get("message_id", None),
            query_result=_from_dict(d, "query_result", Result),
            space_id=d.get("space_id", None),
            status=_enum(d, "status", MessageStatus),
            user_id=_int64(d, "user_id"),
        )


@dataclass
class GenieMessageComment:
    """A comment on a Genie conversation message."""

    space_id: str
    """Genie space ID"""

    conversation_id: str
    """Conversation ID"""

    message_id: str
    """Message ID"""

    message_comment_id: str
    """Comment ID"""

    content: str
    """Comment text content"""

    created_timestamp: Optional[int] = None
    """Timestamp when the comment was created"""

    user_id: Optional[int] = None
    """ID of the user who created the comment"""

    def as_dict(self) -> dict:
        """Serializes the GenieMessageComment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.content is not None:
            body["content"] = self.content
        if self.conversation_id is not None:
            body["conversation_id"] = self.conversation_id
        if self.created_timestamp is not None:
            body["created_timestamp"] = self.created_timestamp
        if self.message_comment_id is not None:
            body["message_comment_id"] = self.message_comment_id
        if self.message_id is not None:
            body["message_id"] = self.message_id
        if self.space_id is not None:
            body["space_id"] = self.space_id
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieMessageComment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.content is not None:
            body["content"] = self.content
        if self.conversation_id is not None:
            body["conversation_id"] = self.conversation_id
        if self.created_timestamp is not None:
            body["created_timestamp"] = self.created_timestamp
        if self.message_comment_id is not None:
            body["message_comment_id"] = self.message_comment_id
        if self.message_id is not None:
            body["message_id"] = self.message_id
        if self.space_id is not None:
            body["space_id"] = self.space_id
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieMessageComment:
        """Deserializes the GenieMessageComment from a dictionary."""
        return cls(
            content=d.get("content", None),
            conversation_id=d.get("conversation_id", None),
            created_timestamp=_int64(d, "created_timestamp"),
            message_comment_id=d.get("message_comment_id", None),
            message_id=d.get("message_id", None),
            space_id=d.get("space_id", None),
            user_id=_int64(d, "user_id"),
        )


@dataclass
class GenieQueryAttachment:
    description: Optional[str] = None
    """Description of the query"""

    id: Optional[str] = None

    last_updated_timestamp: Optional[int] = None
    """Time when the user updated the query last"""

    parameters: Optional[List[QueryAttachmentParameter]] = None
    """The parameters of the SQL query, when the query is parameterized."""

    query: Optional[str] = None
    """AI generated SQL query"""

    query_result_metadata: Optional[GenieResultMetadata] = None
    """Metadata associated with the query result."""

    statement_id: Optional[str] = None
    """Statement Execution API statement id. Use [Get status, manifest, and result first
    chunk](:method:statementexecution/getstatement) to get the full result data."""

    thoughts: Optional[List[Thought]] = None
    """Insights into how Genie came to generate the SQL."""

    title: Optional[str] = None
    """Name of the query"""

    def as_dict(self) -> dict:
        """Serializes the GenieQueryAttachment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.description is not None:
            body["description"] = self.description
        if self.id is not None:
            body["id"] = self.id
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.parameters:
            body["parameters"] = [v.as_dict() for v in self.parameters]
        if self.query is not None:
            body["query"] = self.query
        if self.query_result_metadata:
            body["query_result_metadata"] = self.query_result_metadata.as_dict()
        if self.statement_id is not None:
            body["statement_id"] = self.statement_id
        if self.thoughts:
            body["thoughts"] = [v.as_dict() for v in self.thoughts]
        if self.title is not None:
            body["title"] = self.title
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieQueryAttachment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.description is not None:
            body["description"] = self.description
        if self.id is not None:
            body["id"] = self.id
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.parameters:
            body["parameters"] = self.parameters
        if self.query is not None:
            body["query"] = self.query
        if self.query_result_metadata:
            body["query_result_metadata"] = self.query_result_metadata
        if self.statement_id is not None:
            body["statement_id"] = self.statement_id
        if self.thoughts:
            body["thoughts"] = self.thoughts
        if self.title is not None:
            body["title"] = self.title
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieQueryAttachment:
        """Deserializes the GenieQueryAttachment from a dictionary."""
        return cls(
            description=d.get("description", None),
            id=d.get("id", None),
            last_updated_timestamp=_int64(d, "last_updated_timestamp"),
            parameters=_repeated_dict(d, "parameters", QueryAttachmentParameter),
            query=d.get("query", None),
            query_result_metadata=_from_dict(d, "query_result_metadata", GenieResultMetadata),
            statement_id=d.get("statement_id", None),
            thoughts=_repeated_dict(d, "thoughts", Thought),
            title=d.get("title", None),
        )


@dataclass
class GenieResultMetadata:
    is_truncated: Optional[bool] = None
    """Indicates whether the result set is truncated."""

    row_count: Optional[int] = None
    """The number of rows in the result set."""

    def as_dict(self) -> dict:
        """Serializes the GenieResultMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.is_truncated is not None:
            body["is_truncated"] = self.is_truncated
        if self.row_count is not None:
            body["row_count"] = self.row_count
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieResultMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.is_truncated is not None:
            body["is_truncated"] = self.is_truncated
        if self.row_count is not None:
            body["row_count"] = self.row_count
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieResultMetadata:
        """Deserializes the GenieResultMetadata from a dictionary."""
        return cls(is_truncated=d.get("is_truncated", None), row_count=_int64(d, "row_count"))


@dataclass
class GenieSpace:
    """A Genie space that business users query in natural language. Its configuration (data sources,
    instructions, sample questions and benchmarks) travels as a JSON string in ``serialized_space``;
    the other fields are metadata about the space."""

    space_id: str
    """Genie space ID"""

    title: str
    """Title of the Genie Space"""

    create_time: Optional[Timestamp] = None
    """Time when the Genie space was created."""

    description: Optional[str] = None
    """Description of the Genie Space"""

    etag: Optional[str] = None
    """ETag for this space. Pass this value back in the update request to prevent overwriting
    concurrent changes."""

    parent_path: Optional[str] = None
    """Path of the workspace folder that contains the space."""

    serialized_space: Optional[str] = None
    """Configuration of the space (data sources, instructions, sample questions and benchmarks) as a
    JSON string. [Get Genie Space](:method:genie/getspace) returns it only when
    ``include_serialized_space`` is true, and List Genie spaces never returns it. For the JSON
    format and its validation rules, see
    https://docs.databricks.com/aws/en/genie-agents/conversation-api."""

    update_time: Optional[Timestamp] = None
    """Time when the Genie space was last modified, matching the value shown in the Genie Agent UI."""

    warehouse_id: Optional[str] = None
    """ID of the SQL warehouse that runs the queries Genie generates for this space."""

    def as_dict(self) -> dict:
        """Serializes the GenieSpace into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.description is not None:
            body["description"] = self.description
        if self.etag is not None:
            body["etag"] = self.etag
        if self.parent_path is not None:
            body["parent_path"] = self.parent_path
        if self.serialized_space is not None:
            body["serialized_space"] = self.serialized_space
        if self.space_id is not None:
            body["space_id"] = self.space_id
        if self.title is not None:
            body["title"] = self.title
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        if self.warehouse_id is not None:
            body["warehouse_id"] = self.warehouse_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieSpace into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.description is not None:
            body["description"] = self.description
        if self.etag is not None:
            body["etag"] = self.etag
        if self.parent_path is not None:
            body["parent_path"] = self.parent_path
        if self.serialized_space is not None:
            body["serialized_space"] = self.serialized_space
        if self.space_id is not None:
            body["space_id"] = self.space_id
        if self.title is not None:
            body["title"] = self.title
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.warehouse_id is not None:
            body["warehouse_id"] = self.warehouse_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieSpace:
        """Deserializes the GenieSpace from a dictionary."""
        return cls(
            create_time=_timestamp(d, "create_time"),
            description=d.get("description", None),
            etag=d.get("etag", None),
            parent_path=d.get("parent_path", None),
            serialized_space=d.get("serialized_space", None),
            space_id=d.get("space_id", None),
            title=d.get("title", None),
            update_time=_timestamp(d, "update_time"),
            warehouse_id=d.get("warehouse_id", None),
        )


@dataclass
class GenieStartConversationResponse:
    message_id: str
    """Message ID"""

    conversation_id: str
    """Conversation ID"""

    conversation: Optional[GenieConversation] = None
    """The newly created conversation."""

    message: Optional[GenieMessage] = None
    """The first message of the conversation, in its initial state."""

    def as_dict(self) -> dict:
        """Serializes the GenieStartConversationResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.conversation:
            body["conversation"] = self.conversation.as_dict()
        if self.conversation_id is not None:
            body["conversation_id"] = self.conversation_id
        if self.message:
            body["message"] = self.message.as_dict()
        if self.message_id is not None:
            body["message_id"] = self.message_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieStartConversationResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.conversation:
            body["conversation"] = self.conversation
        if self.conversation_id is not None:
            body["conversation_id"] = self.conversation_id
        if self.message:
            body["message"] = self.message
        if self.message_id is not None:
            body["message_id"] = self.message_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieStartConversationResponse:
        """Deserializes the GenieStartConversationResponse from a dictionary."""
        return cls(
            conversation=_from_dict(d, "conversation", GenieConversation),
            conversation_id=d.get("conversation_id", None),
            message=_from_dict(d, "message", GenieMessage),
            message_id=d.get("message_id", None),
        )


@dataclass
class GenieSuggestedQuestionsAttachment:
    """Follow-up questions suggested by Genie"""

    questions: Optional[List[str]] = None
    """The suggested follow-up questions"""

    def as_dict(self) -> dict:
        """Serializes the GenieSuggestedQuestionsAttachment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.questions:
            body["questions"] = [v for v in self.questions]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieSuggestedQuestionsAttachment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.questions:
            body["questions"] = self.questions
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieSuggestedQuestionsAttachment:
        """Deserializes the GenieSuggestedQuestionsAttachment from a dictionary."""
        return cls(questions=d.get("questions", None))


@dataclass
class GenieVizAttachment:
    """Visualization generated by Genie for a query result. Use the attachment ID with the download
    visualization API to retrieve the rendered image."""

    query_attachment_id: Optional[str] = None
    """The ID of the query attachment the visualization was generated from"""

    title: Optional[str] = None
    """Name of the visualization"""

    def as_dict(self) -> dict:
        """Serializes the GenieVizAttachment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.query_attachment_id is not None:
            body["query_attachment_id"] = self.query_attachment_id
        if self.title is not None:
            body["title"] = self.title
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenieVizAttachment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.query_attachment_id is not None:
            body["query_attachment_id"] = self.query_attachment_id
        if self.title is not None:
            body["title"] = self.title
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenieVizAttachment:
        """Deserializes the GenieVizAttachment from a dictionary."""
        return cls(query_attachment_id=d.get("query_attachment_id", None), title=d.get("title", None))


@dataclass
class GetPublishedDashboardTokenInfoResponse:
    authorization_details: Optional[List[AuthorizationDetails]] = None
    """Authorization constraints that restrict the minted token to viewing the published dashboard and
    querying the serving endpoints listed in ``serving_endpoint_ids``. Pass them to the OAuth token
    endpoint serialized as a JSON array."""

    custom_claim: Optional[str] = None
    """Custom claim that carries ``external_value`` and ``external_viewer_id`` into the minted token.
    It is only present when at least one of those query parameters was provided. Format:
    ``urn:aibi:external_data:<external_value>:<external_viewer_id>:<dashboard_id>``"""

    scope: Optional[str] = None
    """The space-separated OAuth scopes to request when minting the token."""

    def as_dict(self) -> dict:
        """Serializes the GetPublishedDashboardTokenInfoResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.authorization_details:
            body["authorization_details"] = [v.as_dict() for v in self.authorization_details]
        if self.custom_claim is not None:
            body["custom_claim"] = self.custom_claim
        if self.scope is not None:
            body["scope"] = self.scope
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetPublishedDashboardTokenInfoResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.authorization_details:
            body["authorization_details"] = self.authorization_details
        if self.custom_claim is not None:
            body["custom_claim"] = self.custom_claim
        if self.scope is not None:
            body["scope"] = self.scope
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetPublishedDashboardTokenInfoResponse:
        """Deserializes the GetPublishedDashboardTokenInfoResponse from a dictionary."""
        return cls(
            authorization_details=_repeated_dict(d, "authorization_details", AuthorizationDetails),
            custom_claim=d.get("custom_claim", None),
            scope=d.get("scope", None),
        )


class LifecycleState(Enum):
    ACTIVE = "ACTIVE"
    TRASHED = "TRASHED"


@dataclass
class ListDashboardsResponse:
    dashboards: Optional[List[Dashboard]] = None

    next_page_token: Optional[str] = None
    """A token, which can be sent as ``page_token`` to retrieve the next page. If this field is
    omitted, there are no subsequent dashboards."""

    def as_dict(self) -> dict:
        """Serializes the ListDashboardsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dashboards:
            body["dashboards"] = [v.as_dict() for v in self.dashboards]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListDashboardsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dashboards:
            body["dashboards"] = self.dashboards
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListDashboardsResponse:
        """Deserializes the ListDashboardsResponse from a dictionary."""
        return cls(
            dashboards=_repeated_dict(d, "dashboards", Dashboard), next_page_token=d.get("next_page_token", None)
        )


@dataclass
class ListSchedulesResponse:
    next_page_token: Optional[str] = None
    """A token that can be used as a ``page_token`` in subsequent requests to retrieve the next page of
    results. If this field is omitted, there are no subsequent schedules."""

    schedules: Optional[List[Schedule]] = None

    def as_dict(self) -> dict:
        """Serializes the ListSchedulesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.schedules:
            body["schedules"] = [v.as_dict() for v in self.schedules]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListSchedulesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.schedules:
            body["schedules"] = self.schedules
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListSchedulesResponse:
        """Deserializes the ListSchedulesResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), schedules=_repeated_dict(d, "schedules", Schedule))


@dataclass
class ListSubscriptionsResponse:
    next_page_token: Optional[str] = None
    """A token that can be used as a ``page_token`` in subsequent requests to retrieve the next page of
    results. If this field is omitted, there are no subsequent subscriptions."""

    subscriptions: Optional[List[Subscription]] = None

    def as_dict(self) -> dict:
        """Serializes the ListSubscriptionsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.subscriptions:
            body["subscriptions"] = [v.as_dict() for v in self.subscriptions]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListSubscriptionsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.subscriptions:
            body["subscriptions"] = self.subscriptions
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListSubscriptionsResponse:
        """Deserializes the ListSubscriptionsResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            subscriptions=_repeated_dict(d, "subscriptions", Subscription),
        )


@dataclass
class MessageError:
    error: Optional[str] = None
    """A human-readable description of the error."""

    type: Optional[MessageErrorType] = None
    """The category of the error."""

    def as_dict(self) -> dict:
        """Serializes the MessageError into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.error is not None:
            body["error"] = self.error
        if self.type is not None:
            body["type"] = self.type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MessageError into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.error is not None:
            body["error"] = self.error
        if self.type is not None:
            body["type"] = self.type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MessageError:
        """Deserializes the MessageError from a dictionary."""
        return cls(error=d.get("error", None), type=_enum(d, "type", MessageErrorType))


class MessageErrorType(Enum):
    BLOCK_MULTIPLE_EXECUTIONS_EXCEPTION = "BLOCK_MULTIPLE_EXECUTIONS_EXCEPTION"
    CHAT_COMPLETION_CLIENT_EXCEPTION = "CHAT_COMPLETION_CLIENT_EXCEPTION"
    CHAT_COMPLETION_CLIENT_TIMEOUT_EXCEPTION = "CHAT_COMPLETION_CLIENT_TIMEOUT_EXCEPTION"
    CHAT_COMPLETION_NETWORK_EXCEPTION = "CHAT_COMPLETION_NETWORK_EXCEPTION"
    CONTENT_FILTER_EXCEPTION = "CONTENT_FILTER_EXCEPTION"
    CONTEXT_EXCEEDED_EXCEPTION = "CONTEXT_EXCEEDED_EXCEPTION"
    COULD_NOT_GET_DASHBOARD_SCHEMA_EXCEPTION = "COULD_NOT_GET_DASHBOARD_SCHEMA_EXCEPTION"
    COULD_NOT_GET_MODEL_DEPLOYMENTS_EXCEPTION = "COULD_NOT_GET_MODEL_DEPLOYMENTS_EXCEPTION"
    COULD_NOT_GET_UC_SCHEMA_EXCEPTION = "COULD_NOT_GET_UC_SCHEMA_EXCEPTION"
    DEPLOYMENT_NOT_FOUND_EXCEPTION = "DEPLOYMENT_NOT_FOUND_EXCEPTION"
    DESCRIBE_QUERY_INVALID_SQL_ERROR = "DESCRIBE_QUERY_INVALID_SQL_ERROR"
    DESCRIBE_QUERY_TIMEOUT = "DESCRIBE_QUERY_TIMEOUT"
    DESCRIBE_QUERY_UNEXPECTED_FAILURE = "DESCRIBE_QUERY_UNEXPECTED_FAILURE"
    EXCEEDED_MAX_TOKEN_LENGTH_EXCEPTION = "EXCEEDED_MAX_TOKEN_LENGTH_EXCEPTION"
    FUNCTIONS_NOT_AVAILABLE_EXCEPTION = "FUNCTIONS_NOT_AVAILABLE_EXCEPTION"
    FUNCTION_ARGUMENTS_INVALID_EXCEPTION = "FUNCTION_ARGUMENTS_INVALID_EXCEPTION"
    FUNCTION_ARGUMENTS_INVALID_JSON_EXCEPTION = "FUNCTION_ARGUMENTS_INVALID_JSON_EXCEPTION"
    FUNCTION_ARGUMENTS_INVALID_TYPE_EXCEPTION = "FUNCTION_ARGUMENTS_INVALID_TYPE_EXCEPTION"
    FUNCTION_CALL_MISSING_PARAMETER_EXCEPTION = "FUNCTION_CALL_MISSING_PARAMETER_EXCEPTION"
    GENERATED_SQL_QUERY_TOO_LONG_EXCEPTION = "GENERATED_SQL_QUERY_TOO_LONG_EXCEPTION"
    GENERIC_CHAT_COMPLETION_EXCEPTION = "GENERIC_CHAT_COMPLETION_EXCEPTION"
    GENERIC_CHAT_COMPLETION_SERVICE_EXCEPTION = "GENERIC_CHAT_COMPLETION_SERVICE_EXCEPTION"
    GENERIC_SQL_EXEC_API_CALL_EXCEPTION = "GENERIC_SQL_EXEC_API_CALL_EXCEPTION"
    ILLEGAL_PARAMETER_DEFINITION_EXCEPTION = "ILLEGAL_PARAMETER_DEFINITION_EXCEPTION"
    INTERNAL_CATALOG_ASSET_CREATION_FAILED_EXCEPTION = "INTERNAL_CATALOG_ASSET_CREATION_FAILED_EXCEPTION"
    INTERNAL_CATALOG_ASSET_CREATION_ONGOING_EXCEPTION = "INTERNAL_CATALOG_ASSET_CREATION_ONGOING_EXCEPTION"
    INTERNAL_CATALOG_ASSET_CREATION_UNSUPPORTED_EXCEPTION = "INTERNAL_CATALOG_ASSET_CREATION_UNSUPPORTED_EXCEPTION"
    INTERNAL_CATALOG_MISSING_UC_PATH_EXCEPTION = "INTERNAL_CATALOG_MISSING_UC_PATH_EXCEPTION"
    INTERNAL_CATALOG_PATH_OVERLAP_EXCEPTION = "INTERNAL_CATALOG_PATH_OVERLAP_EXCEPTION"
    INVALID_CERTIFIED_ANSWER_FUNCTION_EXCEPTION = "INVALID_CERTIFIED_ANSWER_FUNCTION_EXCEPTION"
    INVALID_CERTIFIED_ANSWER_IDENTIFIER_EXCEPTION = "INVALID_CERTIFIED_ANSWER_IDENTIFIER_EXCEPTION"
    INVALID_CHAT_COMPLETION_JSON_EXCEPTION = "INVALID_CHAT_COMPLETION_JSON_EXCEPTION"
    INVALID_COMPLETION_REQUEST_EXCEPTION = "INVALID_COMPLETION_REQUEST_EXCEPTION"
    INVALID_FUNCTION_CALL_EXCEPTION = "INVALID_FUNCTION_CALL_EXCEPTION"
    INVALID_SQL_MULTIPLE_DATASET_REFERENCES_EXCEPTION = "INVALID_SQL_MULTIPLE_DATASET_REFERENCES_EXCEPTION"
    INVALID_SQL_MULTIPLE_STATEMENTS_EXCEPTION = "INVALID_SQL_MULTIPLE_STATEMENTS_EXCEPTION"
    INVALID_SQL_UNKNOWN_TABLE_EXCEPTION = "INVALID_SQL_UNKNOWN_TABLE_EXCEPTION"
    INVALID_TABLE_IDENTIFIER_EXCEPTION = "INVALID_TABLE_IDENTIFIER_EXCEPTION"
    LOCAL_CONTEXT_EXCEEDED_EXCEPTION = "LOCAL_CONTEXT_EXCEEDED_EXCEPTION"
    MESSAGE_ATTACHMENT_TOO_LONG_ERROR = "MESSAGE_ATTACHMENT_TOO_LONG_ERROR"
    MESSAGE_CANCELLED_WHILE_EXECUTING_EXCEPTION = "MESSAGE_CANCELLED_WHILE_EXECUTING_EXCEPTION"
    MESSAGE_DELETED_WHILE_EXECUTING_EXCEPTION = "MESSAGE_DELETED_WHILE_EXECUTING_EXCEPTION"
    MESSAGE_UPDATED_WHILE_EXECUTING_EXCEPTION = "MESSAGE_UPDATED_WHILE_EXECUTING_EXCEPTION"
    MISSING_SQL_QUERY_EXCEPTION = "MISSING_SQL_QUERY_EXCEPTION"
    NO_DEPLOYMENTS_AVAILABLE_TO_WORKSPACE = "NO_DEPLOYMENTS_AVAILABLE_TO_WORKSPACE"
    NO_QUERY_TO_VISUALIZE_EXCEPTION = "NO_QUERY_TO_VISUALIZE_EXCEPTION"
    NO_TABLES_TO_QUERY_EXCEPTION = "NO_TABLES_TO_QUERY_EXCEPTION"
    RATE_LIMIT_EXCEEDED_GENERIC_EXCEPTION = "RATE_LIMIT_EXCEEDED_GENERIC_EXCEPTION"
    RATE_LIMIT_EXCEEDED_SPECIFIED_WAIT_EXCEPTION = "RATE_LIMIT_EXCEEDED_SPECIFIED_WAIT_EXCEPTION"
    REPLY_PROCESS_TIMEOUT_EXCEPTION = "REPLY_PROCESS_TIMEOUT_EXCEPTION"
    RETRYABLE_PROCESSING_EXCEPTION = "RETRYABLE_PROCESSING_EXCEPTION"
    SQL_EXECUTION_EXCEPTION = "SQL_EXECUTION_EXCEPTION"
    STOP_PROCESS_DUE_TO_AUTO_REGENERATE = "STOP_PROCESS_DUE_TO_AUTO_REGENERATE"
    TABLES_MISSING_EXCEPTION = "TABLES_MISSING_EXCEPTION"
    TOO_MANY_CERTIFIED_ANSWERS_EXCEPTION = "TOO_MANY_CERTIFIED_ANSWERS_EXCEPTION"
    TOO_MANY_TABLES_EXCEPTION = "TOO_MANY_TABLES_EXCEPTION"
    UNEXPECTED_REPLY_PROCESS_EXCEPTION = "UNEXPECTED_REPLY_PROCESS_EXCEPTION"
    UNKNOWN_AI_MODEL = "UNKNOWN_AI_MODEL"
    UNSUPPORTED_CONVERSATION_TYPE_EXCEPTION = "UNSUPPORTED_CONVERSATION_TYPE_EXCEPTION"
    WAREHOUSE_ACCESS_MISSING_EXCEPTION = "WAREHOUSE_ACCESS_MISSING_EXCEPTION"
    WAREHOUSE_NOT_FOUND_EXCEPTION = "WAREHOUSE_NOT_FOUND_EXCEPTION"


class MessageStatus(Enum):
    """MessageStatus. The possible values are:

    - ``FETCHING_METADATA``: Fetching metadata from the data sources.
    - ``FILTERING_CONTEXT``: Running smart context step to determine relevant context.
    - ``ASKING_AI``: Waiting for the LLM to respond to the user's question.
    - ``PENDING_WAREHOUSE``: Waiting for warehouse before the SQL query can start executing.
    - ``EXECUTING_QUERY``: Executing a generated SQL query. Get the SQL query result by calling
      [getMessageAttachmentQueryResult](:method:genie/getMessageAttachmentQueryResult) API.
    - ``FAILED``: The response generation or query execution failed. See ``error`` field.
    - ``COMPLETED``: Message processing is completed. Results are in the ``attachments`` field. Get
      the SQL query result by calling
      [getMessageAttachmentQueryResult](:method:genie/getMessageAttachmentQueryResult) API.
    - ``SUBMITTED``: Message has been submitted.
    - ``QUERY_RESULT_EXPIRED``: SQL result is not available anymore. The user needs to rerun the
      query. Rerun the SQL query result by calling
      [executeMessageAttachmentQuery](:method:genie/executeMessageAttachmentQuery) API.
    - ``CANCELLED``: Message has been cancelled."""

    ASKING_AI = "ASKING_AI"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    EXECUTING_QUERY = "EXECUTING_QUERY"
    FAILED = "FAILED"
    FETCHING_METADATA = "FETCHING_METADATA"
    FILTERING_CONTEXT = "FILTERING_CONTEXT"
    PENDING_WAREHOUSE = "PENDING_WAREHOUSE"
    QUERY_RESULT_EXPIRED = "QUERY_RESULT_EXPIRED"
    SUBMITTED = "SUBMITTED"


@dataclass
class PublishedDashboard:
    display_name: Optional[str] = None
    """The display name of the published dashboard."""

    embed_credentials: Optional[bool] = None
    """Whether the publisher's credentials are embedded in the published dashboard. When true, viewers
    run the dashboard's queries with the publisher's data permissions (shared data permissions);
    when false, each viewer runs them with their own data permissions."""

    revision_create_time: Optional[str] = None
    """The timestamp of when the current published version was created, that is, when the dashboard was
    last published."""

    warehouse_id: Optional[str] = None
    """The ID of the SQL warehouse that runs the published dashboard's queries. It is the warehouse
    given when the dashboard was published, or the draft's warehouse if none was given."""

    def as_dict(self) -> dict:
        """Serializes the PublishedDashboard into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.embed_credentials is not None:
            body["embed_credentials"] = self.embed_credentials
        if self.revision_create_time is not None:
            body["revision_create_time"] = self.revision_create_time
        if self.warehouse_id is not None:
            body["warehouse_id"] = self.warehouse_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PublishedDashboard into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.embed_credentials is not None:
            body["embed_credentials"] = self.embed_credentials
        if self.revision_create_time is not None:
            body["revision_create_time"] = self.revision_create_time
        if self.warehouse_id is not None:
            body["warehouse_id"] = self.warehouse_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PublishedDashboard:
        """Deserializes the PublishedDashboard from a dictionary."""
        return cls(
            display_name=d.get("display_name", None),
            embed_credentials=d.get("embed_credentials", None),
            revision_create_time=d.get("revision_create_time", None),
            warehouse_id=d.get("warehouse_id", None),
        )


@dataclass
class QueryAttachmentParameter:
    keyword: Optional[str] = None
    """The name of the parameter as referenced in the SQL query."""

    sql_type: Optional[str] = None
    """The SQL type of the parameter value."""

    value: Optional[str] = None
    """The value bound to the parameter."""

    def as_dict(self) -> dict:
        """Serializes the QueryAttachmentParameter into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.keyword is not None:
            body["keyword"] = self.keyword
        if self.sql_type is not None:
            body["sql_type"] = self.sql_type
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the QueryAttachmentParameter into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.keyword is not None:
            body["keyword"] = self.keyword
        if self.sql_type is not None:
            body["sql_type"] = self.sql_type
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> QueryAttachmentParameter:
        """Deserializes the QueryAttachmentParameter from a dictionary."""
        return cls(keyword=d.get("keyword", None), sql_type=d.get("sql_type", None), value=d.get("value", None))


@dataclass
class Result:
    is_truncated: Optional[bool] = None
    """If result is truncated"""

    row_count: Optional[int] = None
    """Row count of the result"""

    statement_id: Optional[str] = None
    """Statement Execution API statement id. Use [Get status, manifest, and result first
    chunk](:method:statementexecution/getstatement) to get the full result data."""

    statement_id_signature: Optional[str] = None
    """JWT corresponding to the statement contained in this result"""

    def as_dict(self) -> dict:
        """Serializes the Result into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.is_truncated is not None:
            body["is_truncated"] = self.is_truncated
        if self.row_count is not None:
            body["row_count"] = self.row_count
        if self.statement_id is not None:
            body["statement_id"] = self.statement_id
        if self.statement_id_signature is not None:
            body["statement_id_signature"] = self.statement_id_signature
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Result into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.is_truncated is not None:
            body["is_truncated"] = self.is_truncated
        if self.row_count is not None:
            body["row_count"] = self.row_count
        if self.statement_id is not None:
            body["statement_id"] = self.statement_id
        if self.statement_id_signature is not None:
            body["statement_id_signature"] = self.statement_id_signature
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Result:
        """Deserializes the Result from a dictionary."""
        return cls(
            is_truncated=d.get("is_truncated", None),
            row_count=_int64(d, "row_count"),
            statement_id=d.get("statement_id", None),
            statement_id_signature=d.get("statement_id_signature", None),
        )


@dataclass
class RevertDashboardResponse:
    """Response to revert a dashboard draft to its last published state."""

    dashboard: Optional[Dashboard] = None
    """The reverted dashboard."""

    def as_dict(self) -> dict:
        """Serializes the RevertDashboardResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dashboard:
            body["dashboard"] = self.dashboard.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RevertDashboardResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dashboard:
            body["dashboard"] = self.dashboard
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RevertDashboardResponse:
        """Deserializes the RevertDashboardResponse from a dictionary."""
        return cls(dashboard=_from_dict(d, "dashboard", Dashboard))


@dataclass
class Schedule:
    """A schedule periodically runs a dashboard on a cron cadence. Each run executes the dashboard's
    queries to refresh its cached data and sends a snapshot of the dashboard to the schedule's
    subscribers. See `Manage scheduled dashboard updates and subscriptions
    <https://docs.databricks.com/dashboards/share/schedule-subscribe>`__ for details."""

    cron_schedule: CronSchedule
    """The cron expression and time zone that define when the schedule runs."""

    attachment: Optional[ScheduleAttachment] = None
    """The configuration for the files attached to the dashboard snapshot notification. It controls the
    underlying data of dashboard widgets that are attached as data files and which pages are
    included in the attached PDF. If not specified, only the first dashboard page is included in the
    attached PDF, and no tabular data files are attached."""

    create_time: Optional[str] = None
    """A timestamp indicating when the schedule was created."""

    custom_subject: Optional[str] = None
    """Allows users to specify a custom subject line on the email sent to subscribers."""

    dashboard_id: Optional[str] = None
    """UUID identifying the dashboard to which the schedule belongs."""

    display_name: Optional[str] = None
    """The name of the schedule, as shown in the dashboard's list of schedules."""

    etag: Optional[str] = None
    """The etag for the schedule. Must be left empty on create, must be provided on updates to ensure
    that the schedule has not been modified since the last read, and can be optionally provided on
    delete."""

    filters: Optional[List[ScheduleFilter]] = None
    """Dashboard filter values applied during schedule execution. Each entry targets a filter widget by
    ``page_id`` and ``widget_id``. The limit is server-configured."""

    pause_status: Optional[SchedulePauseStatus] = None
    """Whether the schedule is paused. A paused schedule keeps its configuration and subscribers, but
    the dashboard is not refreshed and no notifications are sent until the schedule is unpaused."""

    schedule_id: Optional[str] = None
    """UUID identifying the schedule."""

    update_time: Optional[str] = None
    """A timestamp indicating when the schedule was last updated."""

    warehouse_id: Optional[str] = None
    """The ID of the SQL warehouse that runs the dashboard's queries during scheduled refreshes. If
    omitted, the warehouse of the published dashboard is used."""

    def as_dict(self) -> dict:
        """Serializes the Schedule into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.attachment:
            body["attachment"] = self.attachment.as_dict()
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.cron_schedule:
            body["cron_schedule"] = self.cron_schedule.as_dict()
        if self.custom_subject is not None:
            body["custom_subject"] = self.custom_subject
        if self.dashboard_id is not None:
            body["dashboard_id"] = self.dashboard_id
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.etag is not None:
            body["etag"] = self.etag
        if self.filters:
            body["filters"] = [v.as_dict() for v in self.filters]
        if self.pause_status is not None:
            body["pause_status"] = self.pause_status.value
        if self.schedule_id is not None:
            body["schedule_id"] = self.schedule_id
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.warehouse_id is not None:
            body["warehouse_id"] = self.warehouse_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Schedule into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.attachment:
            body["attachment"] = self.attachment
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.cron_schedule:
            body["cron_schedule"] = self.cron_schedule
        if self.custom_subject is not None:
            body["custom_subject"] = self.custom_subject
        if self.dashboard_id is not None:
            body["dashboard_id"] = self.dashboard_id
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.etag is not None:
            body["etag"] = self.etag
        if self.filters:
            body["filters"] = self.filters
        if self.pause_status is not None:
            body["pause_status"] = self.pause_status
        if self.schedule_id is not None:
            body["schedule_id"] = self.schedule_id
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.warehouse_id is not None:
            body["warehouse_id"] = self.warehouse_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Schedule:
        """Deserializes the Schedule from a dictionary."""
        return cls(
            attachment=_from_dict(d, "attachment", ScheduleAttachment),
            create_time=d.get("create_time", None),
            cron_schedule=_from_dict(d, "cron_schedule", CronSchedule),
            custom_subject=d.get("custom_subject", None),
            dashboard_id=d.get("dashboard_id", None),
            display_name=d.get("display_name", None),
            etag=d.get("etag", None),
            filters=_repeated_dict(d, "filters", ScheduleFilter),
            pause_status=_enum(d, "pause_status", SchedulePauseStatus),
            schedule_id=d.get("schedule_id", None),
            update_time=d.get("update_time", None),
            warehouse_id=d.get("warehouse_id", None),
        )


@dataclass
class ScheduleAttachment:
    """The configuration for the files attached to the dashboard snapshot notification sent to
    subscribers. ``data_attachment`` describes the underlying data of dashboard widgets attached as
    data files, and ``page_attachment`` describes which dashboard pages are included in the attached
    PDF."""

    data_attachment: Optional[ScheduleAttachmentDataAttachment] = None
    """The configuration for the underlying data of dashboard widgets attached as tabular data files.
    If not specified, no tabular data is attached."""

    page_attachment: Optional[ScheduleAttachmentPageAttachment] = None
    """The selection of dashboard pages included in the attached PDF. If not specified, only the first
    page is included."""

    def as_dict(self) -> dict:
        """Serializes the ScheduleAttachment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.data_attachment:
            body["data_attachment"] = self.data_attachment.as_dict()
        if self.page_attachment:
            body["page_attachment"] = self.page_attachment.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ScheduleAttachment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.data_attachment:
            body["data_attachment"] = self.data_attachment
        if self.page_attachment:
            body["page_attachment"] = self.page_attachment
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ScheduleAttachment:
        """Deserializes the ScheduleAttachment from a dictionary."""
        return cls(
            data_attachment=_from_dict(d, "data_attachment", ScheduleAttachmentDataAttachment),
            page_attachment=_from_dict(d, "page_attachment", ScheduleAttachmentPageAttachment),
        )


@dataclass
class ScheduleAttachmentDataAttachment:
    """The configuration for the tabular data files attached to the dashboard snapshot. ``widgets``
    lists the widgets whose data is exported and ``file_format`` is the output format."""

    file_format: ScheduleAttachmentDataAttachmentFileFormat
    """The file format of the exported tabular data files. Required: one of ``FILE_FORMAT_CSV``,
    ``FILE_FORMAT_TSV``, or ``FILE_FORMAT_EXCEL``."""

    include_applied_filters: Optional[bool] = None
    """When true, the dashboard filter values applied when the schedule runs are included alongside the
    tabular data as an additional attached file."""

    widgets: Optional[List[ScheduleAttachmentDataAttachmentWidget]] = None
    """The widgets whose underlying data is exported. At least one widget must be referenced unless
    ``include_applied_filters`` is true. The number of widgets per schedule is limited to 5 by
    default, across all pages. This limit is configurable on the server. Requests that exceed the
    configured limit are rejected."""

    def as_dict(self) -> dict:
        """Serializes the ScheduleAttachmentDataAttachment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.file_format is not None:
            body["file_format"] = self.file_format.value
        if self.include_applied_filters is not None:
            body["include_applied_filters"] = self.include_applied_filters
        if self.widgets:
            body["widgets"] = [v.as_dict() for v in self.widgets]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ScheduleAttachmentDataAttachment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.file_format is not None:
            body["file_format"] = self.file_format
        if self.include_applied_filters is not None:
            body["include_applied_filters"] = self.include_applied_filters
        if self.widgets:
            body["widgets"] = self.widgets
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ScheduleAttachmentDataAttachment:
        """Deserializes the ScheduleAttachmentDataAttachment from a dictionary."""
        return cls(
            file_format=_enum(d, "file_format", ScheduleAttachmentDataAttachmentFileFormat),
            include_applied_filters=d.get("include_applied_filters", None),
            widgets=_repeated_dict(d, "widgets", ScheduleAttachmentDataAttachmentWidget),
        )


class ScheduleAttachmentDataAttachmentFileFormat(Enum):
    """The output format of an exported tabular data file. Must be set to a value other than
    ``FILE_FORMAT_UNSPECIFIED``."""

    FILE_FORMAT_CSV = "FILE_FORMAT_CSV"
    FILE_FORMAT_EXCEL = "FILE_FORMAT_EXCEL"
    FILE_FORMAT_TSV = "FILE_FORMAT_TSV"


@dataclass
class ScheduleAttachmentDataAttachmentWidget:
    """Identifies the dashboard widget whose data is attached."""

    page_id: str
    """The URL identifier of the page containing the widget. This is the value of the ``name`` field of
    the corresponding entry under ``pages`` in the serialized dashboard definition."""

    widget_id: str
    """The URL identifier of the widget. This is the value of the ``name`` field of the corresponding
    widget under that page's ``layout`` in the serialized dashboard definition."""

    def as_dict(self) -> dict:
        """Serializes the ScheduleAttachmentDataAttachmentWidget into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.page_id is not None:
            body["page_id"] = self.page_id
        if self.widget_id is not None:
            body["widget_id"] = self.widget_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ScheduleAttachmentDataAttachmentWidget into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.page_id is not None:
            body["page_id"] = self.page_id
        if self.widget_id is not None:
            body["widget_id"] = self.widget_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ScheduleAttachmentDataAttachmentWidget:
        """Deserializes the ScheduleAttachmentDataAttachmentWidget from a dictionary."""
        return cls(page_id=d.get("page_id", None), widget_id=d.get("widget_id", None))


@dataclass
class ScheduleAttachmentPageAttachment:
    """The selection of dashboard pages included in the attached PDF. ``page_selection`` chooses
    between all pages, the first page only, or an explicit subset listed in ``page_ids``."""

    page_ids: Optional[List[str]] = None
    """The identifiers of the pages to include in the PDF. Required and non-empty when
    ``page_selection`` is ``PAGE_SELECTION_SUBSET``, and must be empty otherwise. Each value is the
    identifier of a page in the dashboard's serialized definition returned by the Get dashboard API
    (``serialized_dashboard``): the value of the ``name`` field of an entry under ``pages``. At most
    15 IDs, the same limit as the dashboard UI. Create and Update reject a longer list, including
    one returned by Get for a schedule saved outside this API."""

    page_selection: Optional[ScheduleAttachmentPageAttachmentPageSelection] = None
    """How the attached pages are selected. When set to ``PAGE_SELECTION_SUBSET``, the pages to include
    are listed in ``page_ids``. If not set, only the first page is attached."""

    def as_dict(self) -> dict:
        """Serializes the ScheduleAttachmentPageAttachment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.page_ids:
            body["page_ids"] = [v for v in self.page_ids]
        if self.page_selection is not None:
            body["page_selection"] = self.page_selection.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ScheduleAttachmentPageAttachment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.page_ids:
            body["page_ids"] = self.page_ids
        if self.page_selection is not None:
            body["page_selection"] = self.page_selection
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ScheduleAttachmentPageAttachment:
        """Deserializes the ScheduleAttachmentPageAttachment from a dictionary."""
        return cls(
            page_ids=d.get("page_ids", None),
            page_selection=_enum(d, "page_selection", ScheduleAttachmentPageAttachmentPageSelection),
        )


class ScheduleAttachmentPageAttachmentPageSelection(Enum):
    """Determines which dashboard pages are attached to the notification."""

    PAGE_SELECTION_ALL = "PAGE_SELECTION_ALL"
    PAGE_SELECTION_SUBSET = "PAGE_SELECTION_SUBSET"


@dataclass
class ScheduleFilter:
    """A value applied to one filter widget on the dashboard when the schedule runs."""

    page_id: str
    """The URL identifier of the page containing the filter widget. This is the value of the ``name``
    field of the corresponding entry under ``pages`` in the serialized dashboard definition."""

    widget_id: str
    """The URL identifier of the filter widget. This is the value of the ``name`` field of the
    corresponding widget under that page's ``layout`` in the serialized dashboard definition."""

    is_exclude: Optional[bool] = None
    """When true, the filter excludes the given values instead of including them."""

    value: Optional[str] = None
    """The filter value. The format depends on the filter type:
    
    - For text and single-select filters, provide a single value (e.g. ``"value"``).
    - For date and datetime filters, provide the value in ISO 8601 format (e.g.
      ``"2000-01-01T00:00:00"``).
    - For multi-select filters, provide a JSON array of values (e.g. ``"[\"value1\",\"value2\"]"``).
    - For range and date range filters, provide a JSON object with ``start`` and ``end`` (e.g.
      ``"{\"start\":\"1\",\"end\":\"10\"}"``)."""

    def as_dict(self) -> dict:
        """Serializes the ScheduleFilter into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.is_exclude is not None:
            body["is_exclude"] = self.is_exclude
        if self.page_id is not None:
            body["page_id"] = self.page_id
        if self.value is not None:
            body["value"] = self.value
        if self.widget_id is not None:
            body["widget_id"] = self.widget_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ScheduleFilter into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.is_exclude is not None:
            body["is_exclude"] = self.is_exclude
        if self.page_id is not None:
            body["page_id"] = self.page_id
        if self.value is not None:
            body["value"] = self.value
        if self.widget_id is not None:
            body["widget_id"] = self.widget_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ScheduleFilter:
        """Deserializes the ScheduleFilter from a dictionary."""
        return cls(
            is_exclude=d.get("is_exclude", None),
            page_id=d.get("page_id", None),
            value=d.get("value", None),
            widget_id=d.get("widget_id", None),
        )


class SchedulePauseStatus(Enum):
    PAUSED = "PAUSED"
    UNPAUSED = "UNPAUSED"


class ScoreReason(Enum):
    COLUMN_TYPE_DIFFERENCE = "COLUMN_TYPE_DIFFERENCE"
    EMPTY_GOOD_SQL = "EMPTY_GOOD_SQL"
    EMPTY_RESULT = "EMPTY_RESULT"
    LLM_JUDGE_FORMATTING_ERROR = "LLM_JUDGE_FORMATTING_ERROR"
    LLM_JUDGE_INCOMPLETE_OR_PARTIAL_OUTPUT = "LLM_JUDGE_INCOMPLETE_OR_PARTIAL_OUTPUT"
    LLM_JUDGE_INCORRECT_FUNCTION_USAGE = "LLM_JUDGE_INCORRECT_FUNCTION_USAGE"
    LLM_JUDGE_INCORRECT_METRIC_CALCULATION = "LLM_JUDGE_INCORRECT_METRIC_CALCULATION"
    LLM_JUDGE_INCORRECT_TABLE_OR_FIELD_USAGE = "LLM_JUDGE_INCORRECT_TABLE_OR_FIELD_USAGE"
    LLM_JUDGE_INSTRUCTION_COMPLIANCE_OR_MISSING_BUSINESS_LOGIC = (
        "LLM_JUDGE_INSTRUCTION_COMPLIANCE_OR_MISSING_BUSINESS_LOGIC"
    )
    LLM_JUDGE_MISINTERPRETATION_OF_USER_REQUEST = "LLM_JUDGE_MISINTERPRETATION_OF_USER_REQUEST"
    LLM_JUDGE_MISSING_JOIN = "LLM_JUDGE_MISSING_JOIN"
    LLM_JUDGE_MISSING_OR_INCORRECT_AGGREGATION = "LLM_JUDGE_MISSING_OR_INCORRECT_AGGREGATION"
    LLM_JUDGE_MISSING_OR_INCORRECT_FILTER = "LLM_JUDGE_MISSING_OR_INCORRECT_FILTER"
    LLM_JUDGE_MISSING_OR_INCORRECT_JOIN = "LLM_JUDGE_MISSING_OR_INCORRECT_JOIN"
    LLM_JUDGE_OTHER = "LLM_JUDGE_OTHER"
    LLM_JUDGE_SEMANTIC_ERROR = "LLM_JUDGE_SEMANTIC_ERROR"
    LLM_JUDGE_SYNTAX_ERROR = "LLM_JUDGE_SYNTAX_ERROR"
    LLM_JUDGE_WRONG_AGGREGATION = "LLM_JUDGE_WRONG_AGGREGATION"
    LLM_JUDGE_WRONG_COLUMNS = "LLM_JUDGE_WRONG_COLUMNS"
    LLM_JUDGE_WRONG_FILTER = "LLM_JUDGE_WRONG_FILTER"
    RESULT_EXTRA_COLUMNS = "RESULT_EXTRA_COLUMNS"
    RESULT_EXTRA_ROWS = "RESULT_EXTRA_ROWS"
    RESULT_MISSING_COLUMNS = "RESULT_MISSING_COLUMNS"
    RESULT_MISSING_ROWS = "RESULT_MISSING_ROWS"
    SINGLE_CELL_DIFFERENCE = "SINGLE_CELL_DIFFERENCE"


@dataclass
class Subscriber:
    destination_subscriber: Optional[SubscriptionSubscriberDestination] = None
    """The notification destination that receives the subscription, such as an email list or a Slack or
    Microsoft Teams channel. Workspace admins configure notification destinations."""

    user_subscriber: Optional[SubscriptionSubscriberUser] = None
    """The workspace user who receives the subscription."""

    def as_dict(self) -> dict:
        """Serializes the Subscriber into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.destination_subscriber:
            body["destination_subscriber"] = self.destination_subscriber.as_dict()
        if self.user_subscriber:
            body["user_subscriber"] = self.user_subscriber.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Subscriber into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.destination_subscriber:
            body["destination_subscriber"] = self.destination_subscriber
        if self.user_subscriber:
            body["user_subscriber"] = self.user_subscriber
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Subscriber:
        """Deserializes the Subscriber from a dictionary."""
        return cls(
            destination_subscriber=_from_dict(d, "destination_subscriber", SubscriptionSubscriberDestination),
            user_subscriber=_from_dict(d, "user_subscriber", SubscriptionSubscriberUser),
        )


@dataclass
class Subscription:
    """A subscription registers a workspace user or a notification destination as a subscriber of a
    dashboard schedule. Each time the schedule runs, the subscriber receives a snapshot of the
    published dashboard, unless the subscription is refresh-only. See `Manage scheduled dashboard
    updates and subscriptions <https://docs.databricks.com/dashboards/share/schedule-subscribe>`__."""

    subscriber: Subscriber
    """The subscriber that receives the dashboard snapshot. Exactly one of ``user_subscriber`` and
    ``destination_subscriber`` must be set."""

    create_time: Optional[str] = None
    """A timestamp indicating when the subscription was created."""

    created_by_user_id: Optional[int] = None
    """UserId of the user who adds subscribers (users or notification destinations) to the dashboard's
    schedule."""

    dashboard_id: Optional[str] = None
    """UUID identifying the dashboard to which the subscription belongs."""

    etag: Optional[str] = None
    """The etag of the subscription. It must be left empty on create. It can be passed as the ``etag``
    parameter of the delete method to make sure the subscription has not changed since it was read."""

    schedule_id: Optional[str] = None
    """UUID identifying the schedule to which the subscription belongs."""

    skip_notify: Optional[bool] = None
    """Whether the subscription is refresh-only. When true, each scheduled run refreshes the dashboard
    data for the subscriber without sending a notification. Defaults to false. Refresh-only
    subscriptions are only allowed on dashboards published without embedded credentials."""

    subscription_id: Optional[str] = None
    """UUID identifying the subscription."""

    update_time: Optional[str] = None
    """A timestamp indicating when the subscription was last updated."""

    def as_dict(self) -> dict:
        """Serializes the Subscription into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.created_by_user_id is not None:
            body["created_by_user_id"] = self.created_by_user_id
        if self.dashboard_id is not None:
            body["dashboard_id"] = self.dashboard_id
        if self.etag is not None:
            body["etag"] = self.etag
        if self.schedule_id is not None:
            body["schedule_id"] = self.schedule_id
        if self.skip_notify is not None:
            body["skip_notify"] = self.skip_notify
        if self.subscriber:
            body["subscriber"] = self.subscriber.as_dict()
        if self.subscription_id is not None:
            body["subscription_id"] = self.subscription_id
        if self.update_time is not None:
            body["update_time"] = self.update_time
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Subscription into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.created_by_user_id is not None:
            body["created_by_user_id"] = self.created_by_user_id
        if self.dashboard_id is not None:
            body["dashboard_id"] = self.dashboard_id
        if self.etag is not None:
            body["etag"] = self.etag
        if self.schedule_id is not None:
            body["schedule_id"] = self.schedule_id
        if self.skip_notify is not None:
            body["skip_notify"] = self.skip_notify
        if self.subscriber:
            body["subscriber"] = self.subscriber
        if self.subscription_id is not None:
            body["subscription_id"] = self.subscription_id
        if self.update_time is not None:
            body["update_time"] = self.update_time
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Subscription:
        """Deserializes the Subscription from a dictionary."""
        return cls(
            create_time=d.get("create_time", None),
            created_by_user_id=_int64(d, "created_by_user_id"),
            dashboard_id=d.get("dashboard_id", None),
            etag=d.get("etag", None),
            schedule_id=d.get("schedule_id", None),
            skip_notify=d.get("skip_notify", None),
            subscriber=_from_dict(d, "subscriber", Subscriber),
            subscription_id=d.get("subscription_id", None),
            update_time=d.get("update_time", None),
        )


@dataclass
class SubscriptionSubscriberDestination:
    destination_id: str
    """The UUID of the notification destination that receives the subscription, as returned by the
    `Notification Destinations API
    <https://docs.databricks.com/api/workspace/notificationdestinations>`__."""

    def as_dict(self) -> dict:
        """Serializes the SubscriptionSubscriberDestination into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.destination_id is not None:
            body["destination_id"] = self.destination_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SubscriptionSubscriberDestination into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.destination_id is not None:
            body["destination_id"] = self.destination_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SubscriptionSubscriberDestination:
        """Deserializes the SubscriptionSubscriberDestination from a dictionary."""
        return cls(destination_id=d.get("destination_id", None))


@dataclass
class SubscriptionSubscriberUser:
    user_id: int
    """The ID of the workspace user who receives the subscription, as returned by the `Workspace Users
    API <https://docs.databricks.com/api/workspace/users>`__."""

    def as_dict(self) -> dict:
        """Serializes the SubscriptionSubscriberUser into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SubscriptionSubscriberUser into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SubscriptionSubscriberUser:
        """Deserializes the SubscriptionSubscriberUser from a dictionary."""
        return cls(user_id=_int64(d, "user_id"))


@dataclass
class TextAttachment:
    """A text response on a conversation message: the answer, the final summary, or a clarifying
    follow-up question, along with optional phase and verification metadata."""

    content: Optional[str] = None
    """AI generated message"""

    id: Optional[str] = None

    purpose: Optional[TextAttachmentPurpose] = None
    """Purpose of this text attachment. A completed message may contain more than one text attachment
    (for example a clarifying follow-up question alongside the final answer); use this field to tell
    them apart. ``TEXT_ATTACHMENT_PURPOSE_ANSWER`` marks the final answer/summary and
    ``FOLLOW_UP_QUESTION`` marks a clarifying question. Agent-mode messages return the answer as
    their only text attachment."""

    def as_dict(self) -> dict:
        """Serializes the TextAttachment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.content is not None:
            body["content"] = self.content
        if self.id is not None:
            body["id"] = self.id
        if self.purpose is not None:
            body["purpose"] = self.purpose.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TextAttachment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.content is not None:
            body["content"] = self.content
        if self.id is not None:
            body["id"] = self.id
        if self.purpose is not None:
            body["purpose"] = self.purpose
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TextAttachment:
        """Deserializes the TextAttachment from a dictionary."""
        return cls(
            content=d.get("content", None), id=d.get("id", None), purpose=_enum(d, "purpose", TextAttachmentPurpose)
        )


class TextAttachmentPurpose(Enum):
    """Purpose/intent of a text attachment"""

    FOLLOW_UP_QUESTION = "FOLLOW_UP_QUESTION"
    TEXT_ATTACHMENT_PURPOSE_ANSWER = "TEXT_ATTACHMENT_PURPOSE_ANSWER"


@dataclass
class Thought:
    """A single thought in the AI's reasoning process for a query."""

    content: Optional[str] = None
    """The md formatted content for this thought."""

    thought_type: Optional[ThoughtType] = None
    """The category of this thought. The possible values are:
    
    - ``THOUGHT_TYPE_DESCRIPTION``: A high-level description of how the question was interpreted.
    - ``THOUGHT_TYPE_UNDERSTANDING``: How ambiguous parts of the question were resolved.
    - ``THOUGHT_TYPE_DATA_SOURCING``: Which tables or datasets were identified as relevant.
    - ``THOUGHT_TYPE_INSTRUCTIONS``: Which author-defined instructions were referenced.
    - ``THOUGHT_TYPE_STEPS``: The logical steps taken to compute the answer."""

    def as_dict(self) -> dict:
        """Serializes the Thought into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.content is not None:
            body["content"] = self.content
        if self.thought_type is not None:
            body["thought_type"] = self.thought_type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Thought into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.content is not None:
            body["content"] = self.content
        if self.thought_type is not None:
            body["thought_type"] = self.thought_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Thought:
        """Deserializes the Thought from a dictionary."""
        return cls(content=d.get("content", None), thought_type=_enum(d, "thought_type", ThoughtType))


class ThoughtType(Enum):
    """ThoughtType. The possible values are:

    - ``THOUGHT_TYPE_UNSPECIFIED``: Default value that should not be used.
    - ``THOUGHT_TYPE_DESCRIPTION``: A high-level description of how the question was interpreted.
    - ``THOUGHT_TYPE_UNDERSTANDING``: How ambiguous parts of the question were resolved.
    - ``THOUGHT_TYPE_DATA_SOURCING``: Which tables or datasets were identified as relevant.
    - ``THOUGHT_TYPE_INSTRUCTIONS``: Which author-defined instructions were referenced.
    - ``THOUGHT_TYPE_STEPS``: The logical steps taken to compute the answer. The category of a
      Thought. Additional values may be added in the future."""

    THOUGHT_TYPE_DATA_SOURCING = "THOUGHT_TYPE_DATA_SOURCING"
    THOUGHT_TYPE_DESCRIPTION = "THOUGHT_TYPE_DESCRIPTION"
    THOUGHT_TYPE_INSTRUCTIONS = "THOUGHT_TYPE_INSTRUCTIONS"
    THOUGHT_TYPE_STEPS = "THOUGHT_TYPE_STEPS"
    THOUGHT_TYPE_UNDERSTANDING = "THOUGHT_TYPE_UNDERSTANDING"


@dataclass
class TrashDashboardResponse:
    def as_dict(self) -> dict:
        """Serializes the TrashDashboardResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TrashDashboardResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TrashDashboardResponse:
        """Deserializes the TrashDashboardResponse from a dictionary."""
        return cls()


@dataclass
class UnpublishDashboardResponse:
    def as_dict(self) -> dict:
        """Serializes the UnpublishDashboardResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UnpublishDashboardResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UnpublishDashboardResponse:
        """Deserializes the UnpublishDashboardResponse from a dictionary."""
        return cls()


class GenieAPI:
    """Genie provides a no-code experience for business users, powered by AI/BI. Analysts set up spaces that
    business users can use to ask questions using natural language. Genie uses data registered to Unity
    Catalog and requires at least CAN USE permission on a Pro or Serverless SQL warehouse. Also, Databricks
    Assistant must be enabled."""

    def __init__(self, api_client):
        self._api = api_client

    def wait_get_message_genie_completed(
        self,
        conversation_id: str,
        message_id: str,
        space_id: str,
        timeout=timedelta(minutes=20),
        callback: Optional[Callable[[GenieMessage], None]] = None,
    ) -> GenieMessage:
        deadline = time.time() + timeout.total_seconds()
        target_states = (MessageStatus.COMPLETED,)
        failure_states = (MessageStatus.FAILED,)
        status_message = "polling..."
        attempt = 1
        while time.time() < deadline:
            poll = self.get_message(conversation_id=conversation_id, message_id=message_id, space_id=space_id)
            status = poll.status
            status_message = f"current status: {status}"
            if status in target_states:
                return poll
            if callback:
                callback(poll)
            if status in failure_states:
                msg = f"failed to reach COMPLETED, got {status}: {status_message}"
                raise OperationFailed(msg)
            prefix = f"conversation_id={conversation_id}, message_id={message_id}, space_id={space_id}"
            sleep = attempt
            if sleep > 10:
                # sleep 10s max per attempt
                sleep = 10
            _LOG.debug(f"{prefix}: ({status}) {status_message} (sleeping ~{sleep}s)")
            time.sleep(sleep + random.random())
            attempt += 1
        raise TimeoutError(f"timed out after {timeout}: {status_message}")

    def create_message(
        self, space_id: str, conversation_id: str, content: str, *, enable_visualization: Optional[bool] = None
    ) -> Wait[GenieMessage]:
        """Sends a new message in a chat-mode [conversation](:method:genie/startconversation). The AI response
        uses all previously created messages in the conversation to respond. The message is processed
        asynchronously. Poll [Get a conversation message](:method:genie/getmessage) until its ``status`` is
        ``COMPLETED``, ``FAILED``, or ``CANCELLED``.

        :param space_id: str
          The ID associated with the Genie space where the conversation is started.
        :param conversation_id: str
          The ID associated with the conversation.
        :param content: str
          User message content.
        :param enable_visualization: bool (optional)
          Enable visualization generation.

        :returns:
          Long-running operation waiter for :class:`GenieMessage`.
          See :method:wait_get_message_genie_completed for more details.
        """

        body = {}
        if content is not None:
            body["content"] = content
        if enable_visualization is not None:
            body["enable_visualization"] = enable_visualization
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        op_response = self._api.do(
            "POST",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages",
            body=body,
            headers=headers,
        )
        return Wait(
            self.wait_get_message_genie_completed,
            response=GenieMessage.from_dict(op_response),
            conversation_id=conversation_id,
            message_id=op_response["message_id"],
            space_id=space_id,
        )

    def create_message_and_wait(
        self,
        space_id: str,
        conversation_id: str,
        content: str,
        *,
        enable_visualization: Optional[bool] = None,
        timeout=timedelta(minutes=20),
    ) -> GenieMessage:
        return self.create_message(
            content=content,
            conversation_id=conversation_id,
            enable_visualization=enable_visualization,
            space_id=space_id,
        ).result(timeout=timeout)

    def create_message_comment(
        self, space_id: str, conversation_id: str, message_id: str, content: str
    ) -> GenieMessageComment:
        """Create a comment on a conversation message.

        :param space_id: str
          The ID associated with the Genie space.
        :param conversation_id: str
          The ID associated with the conversation.
        :param message_id: str
          The ID associated with the message.
        :param content: str
          Comment text content.

        :returns: :class:`GenieMessageComment`
        """

        body = {}
        if content is not None:
            body["content"] = content
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}/comments",
            body=body,
            headers=headers,
        )
        return GenieMessageComment.from_dict(res)

    def create_space(
        self,
        warehouse_id: str,
        serialized_space: str,
        *,
        description: Optional[str] = None,
        parent_path: Optional[str] = None,
        title: Optional[str] = None,
    ) -> GenieSpace:
        """Creates a Genie space from a serialized payload.

        :param warehouse_id: str
          ID of the SQL warehouse that runs the queries Genie generates for the space, as a 16-character
          hexadecimal string.
        :param serialized_space: str
          Configuration of the new space as a JSON string. The configuration must include at least one table,
          metric view, volume, MCP connection, or sub-agent data source. To copy an existing space, use the
          value that [Get Genie Space](:method:genie/getspace) returns when ``include_serialized_space`` is
          true. For the JSON format and its validation rules, see
          https://docs.databricks.com/aws/en/genie-agents/conversation-api.
        :param description: str (optional)
          Description of the space, up to 16384 bytes.
        :param parent_path: str (optional)
          Path of the workspace folder in which to create the space.
        :param title: str (optional)
          Display name of the new space. A default name is assigned when omitted.

        :returns: :class:`GenieSpace`
        """

        body = {}
        if description is not None:
            body["description"] = description
        if parent_path is not None:
            body["parent_path"] = parent_path
        if serialized_space is not None:
            body["serialized_space"] = serialized_space
        if title is not None:
            body["title"] = title
        if warehouse_id is not None:
            body["warehouse_id"] = warehouse_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/genie/spaces", body=body, headers=headers)
        return GenieSpace.from_dict(res)

    def delete_conversation(self, space_id: str, conversation_id: str):
        """Deletes a conversation and all of its messages. Users can delete their own conversations. Deleting
        another user's conversation requires at least CAN MANAGE permission on the space.

        :param space_id: str
          The ID associated with the Genie space where the conversation is located.
        :param conversation_id: str
          The ID of the conversation to delete.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}", headers=headers)

    def delete_conversation_message(self, space_id: str, conversation_id: str, message_id: str):
        """Delete a conversation message.

        :param space_id: str
          The ID associated with the Genie space where the message is located.
        :param conversation_id: str
          The ID associated with the conversation.
        :param message_id: str
          The ID associated with the message to delete.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do(
            "DELETE",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}",
            headers=headers,
        )

    def download_message_attachment_visualization(self, name: str) -> DownloadMessageAttachmentVisualizationResponse:
        """Download a rendered image of a message visualization attachment. The response body is the raw PNG
        image, not a JSON payload. This is only available if the attachment is a visualization and the message
        status is ``COMPLETED``.

        :param name: str
          The resource name of the attachment to render, in the format
          ``spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}/attachments/{attachment_id}``.

        :returns: :class:`DownloadMessageAttachmentVisualizationResponse`
        """

        headers = {
            "Accept": "application/octet-stream",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/genie/{name}/download-visualization", headers=headers, raw=True)
        return DownloadMessageAttachmentVisualizationResponse.from_dict(res)

    def execute_message_attachment_query(
        self, space_id: str, conversation_id: str, message_id: str, attachment_id: str
    ) -> GenieGetMessageQueryResultResponse:
        """Execute the SQL for a message query attachment. Use this API when the query attachment has expired and
        needs to be re-executed.

        :param space_id: str
          Genie space ID
        :param conversation_id: str
          Conversation ID
        :param message_id: str
          Message ID
        :param attachment_id: str
          Attachment ID

        :returns: :class:`GenieGetMessageQueryResultResponse`
        """

        body = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}/attachments/{attachment_id}/execute-query",
            body=body,
            headers=headers,
        )
        return GenieGetMessageQueryResultResponse.from_dict(res)

    def execute_message_query(
        self, space_id: str, conversation_id: str, message_id: str
    ) -> GenieGetMessageQueryResultResponse:
        """DEPRECATED: Use [Execute Message Attachment Query](:method:genie/executemessageattachmentquery)
        instead.

        :param space_id: str
          Genie space ID
        :param conversation_id: str
          Conversation ID
        :param message_id: str
          Message ID

        :returns: :class:`GenieGetMessageQueryResultResponse`
        """

        body = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}/execute-query",
            body=body,
            headers=headers,
        )
        return GenieGetMessageQueryResultResponse.from_dict(res)

    def generate_download_full_query_result(
        self, space_id: str, conversation_id: str, message_id: str, attachment_id: str
    ) -> GenieGenerateDownloadFullQueryResultResponse:
        """Initiates a new SQL execution and returns a ``download_id`` and ``download_id_signature`` that you can
        use to track the progress of the download. The query result is stored in an external link and can be
        retrieved using the [Get Download Full Query Result](:method:genie/getdownloadfullqueryresult) API.
        Both ``download_id`` and ``download_id_signature`` must be provided when calling the Get endpoint.

        **Warning: Databricks strongly recommends that you protect the URLs that are returned by the
        ``EXTERNAL_LINKS`` disposition.**

        When you use the ``EXTERNAL_LINKS`` disposition, a short-lived cloud-storage URL is generated to
        download the results. The URL contains temporary access credentials, so protect it and do not set an
        ``Authorization`` header in the download request.

        See [Execute Statement](:method:statementexecution/executestatement) for more details.

        :param space_id: str
          Genie space ID
        :param conversation_id: str
          Conversation ID
        :param message_id: str
          Message ID
        :param attachment_id: str
          Attachment ID

        :returns: :class:`GenieGenerateDownloadFullQueryResultResponse`
        """

        body = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}/attachments/{attachment_id}/downloads",
            body=body,
            headers=headers,
        )
        return GenieGenerateDownloadFullQueryResultResponse.from_dict(res)

    def genie_cancel_response(self, agent_id: str, conversation_id: str, response_id: str) -> GenieMessage:
        """Cancels an in-flight agent-mode response. ``response_id`` is the id returned in the
        ``response.created`` event from the agent-mode responses endpoint. The response stops at the next
        agent boundary and its terminal state is returned.

        :param agent_id: str
          The ID of the Genie agent (synonymous with the Genie space ID).
        :param conversation_id: str
          The ID of the conversation containing the response.
        :param response_id: str
          The ID of the response to cancel (the id from the ``response.created`` event).

        :returns: :class:`GenieMessage`
        """

        body = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST",
            f"/api/2.0/genie/agents/{agent_id}/conversations/{conversation_id}/responses/{response_id}/cancel",
            body=body,
            headers=headers,
        )
        return GenieMessage.from_dict(res)

    def genie_create_eval_run(
        self,
        space_id: str,
        *,
        benchmark_question_ids: Optional[List[str]] = None,
        execution_mode: Optional[GenieEvalExecutionMode] = None,
    ) -> GenieEvalRunResponse:
        """Starts a benchmark evaluation run: Genie answers each selected benchmark question, and each response
        is assessed against the benchmark's expected answer. The run executes asynchronously; poll it with
        [Get a benchmark evaluation run](:method:genie/geniegetevalrun) until its status is terminal.

        :param space_id: str
          The ID associated with the Genie space where the evaluations will be executed.
        :param benchmark_question_ids: List[str] (optional)
          IDs of the benchmark questions to evaluate. When empty, every benchmark question for the Agent is
          evaluated.
        :param execution_mode: :class:`GenieEvalExecutionMode` (optional)
          The mode Genie uses to answer the benchmark questions. The request is rejected if the requested
          execution mode is not available for the workspace.

        :returns: :class:`GenieEvalRunResponse`
        """

        body = {}
        if benchmark_question_ids is not None:
            body["benchmark_question_ids"] = [v for v in benchmark_question_ids]
        if execution_mode is not None:
            body["execution_mode"] = execution_mode.value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/genie/spaces/{space_id}/eval-runs", body=body, headers=headers)
        return GenieEvalRunResponse.from_dict(res)

    def genie_get_eval_result_details(self, space_id: str, eval_run_id: str, result_id: str) -> GenieEvalResultDetails:
        """Gets the full result for one benchmark question in an evaluation run: the assessment and its reasons,
        Genie's response, and the expected response. The result must belong to the given run.

        :param space_id: str
          The ID associated with the Genie space where the evaluation run is located.
        :param eval_run_id: str
          The unique identifier for the evaluation run.
        :param result_id: str
          The unique identifier for the evaluation result.

        :returns: :class:`GenieEvalResultDetails`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET", f"/api/2.0/genie/spaces/{space_id}/eval-runs/{eval_run_id}/results/{result_id}", headers=headers
        )
        return GenieEvalResultDetails.from_dict(res)

    def genie_get_eval_run(self, space_id: str, eval_run_id: str) -> GenieEvalRunResponse:
        """Gets the current status and summary counts of a benchmark evaluation run. Poll this method until
        ``eval_run_status`` is terminal: DONE, EVALUATION_CANCELLED or EVALUATION_TIMEOUT.

        :param space_id: str
          The ID associated with the Genie space where the evaluation run is located.
        :param eval_run_id: str
          The ID of the evaluation run, as returned when the run was created.

        :returns: :class:`GenieEvalRunResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/genie/spaces/{space_id}/eval-runs/{eval_run_id}", headers=headers)
        return GenieEvalRunResponse.from_dict(res)

    def genie_list_eval_results(
        self, space_id: str, eval_run_id: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> GenieListEvalResultsResponse:
        """Lists the results of a benchmark evaluation run, one per benchmark question. Each entry carries the
        result status and a snapshot of the question and benchmark answer; the assessment and Genie's response
        are available through the result details method.

        :param space_id: str
          The ID associated with the Genie space where the evaluation run is located.
        :param eval_run_id: str
          The unique identifier for the evaluation run.
        :param page_size: int (optional)
          Maximum number of results to return per page.
        :param page_token: str (optional)
          Opaque token to retrieve the next page of results.

        :returns: :class:`GenieListEvalResultsResponse`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET", f"/api/2.0/genie/spaces/{space_id}/eval-runs/{eval_run_id}/results", query=query, headers=headers
        )
        return GenieListEvalResultsResponse.from_dict(res)

    def genie_list_eval_runs(
        self, space_id: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> GenieListEvalRunsResponse:
        """Lists the benchmark evaluation runs in a Genie space with the current status and summary counts of
        each run.

        :param space_id: str
          The ID associated with the Genie space where the evaluation run is located.
        :param page_size: int (optional)
          Maximum number of evaluation runs to return per page
        :param page_token: str (optional)
          Token to get the next page of results

        :returns: :class:`GenieListEvalRunsResponse`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/genie/spaces/{space_id}/eval-runs", query=query, headers=headers)
        return GenieListEvalRunsResponse.from_dict(res)

    def get_download_full_query_result(
        self,
        space_id: str,
        conversation_id: str,
        message_id: str,
        attachment_id: str,
        download_id: str,
        download_id_signature: str,
    ) -> GenieGetDownloadFullQueryResultResponse:
        """After [Generating a Full Query Result Download](:method:genie/generatedownloadfullqueryresult) and
        successfully receiving a ``download_id`` and ``download_id_signature``, use this API to poll the
        download progress. Both ``download_id`` and ``download_id_signature`` are required to call this
        endpoint. When the download is complete, the API returns the result in the ``EXTERNAL_LINKS``
        disposition, containing one or more external links to the query result files.

        **Warning: Databricks strongly recommends that you protect the URLs that are returned by the
        ``EXTERNAL_LINKS`` disposition.**

        When you use the ``EXTERNAL_LINKS`` disposition, a short-lived cloud-storage URL is generated to
        download the results. The URL contains temporary access credentials, so protect it and do not set an
        ``Authorization`` header in the download request.

        See [Execute Statement](:method:statementexecution/executestatement) for more details.

        :param space_id: str
          Genie space ID
        :param conversation_id: str
          Conversation ID
        :param message_id: str
          Message ID
        :param attachment_id: str
          Attachment ID
        :param download_id: str
          Download ID. This ID is provided by the [Generate Download
          endpoint](:method:genie/generateDownloadFullQueryResult)
        :param download_id_signature: str
          JWT signature for the download_id to ensure secure access to query results

        :returns: :class:`GenieGetDownloadFullQueryResultResponse`
        """

        query = {}
        if download_id_signature is not None:
            query["download_id_signature"] = download_id_signature
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}/attachments/{attachment_id}/downloads/{download_id}",
            query=query,
            headers=headers,
        )
        return GenieGetDownloadFullQueryResultResponse.from_dict(res)

    def get_message(self, space_id: str, conversation_id: str, message_id: str) -> GenieMessage:
        """Gets a message from a chat-mode or agent-mode conversation. For a complete agent-mode transcript, use
        the List conversation items endpoint.

        :param space_id: str
          The ID associated with the Genie space where the target conversation is located.
        :param conversation_id: str
          The ID associated with the target conversation.
        :param message_id: str
          The ID associated with the target message from the identified conversation.

        :returns: :class:`GenieMessage`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}",
            headers=headers,
        )
        return GenieMessage.from_dict(res)

    def get_message_attachment_query_result(
        self, space_id: str, conversation_id: str, message_id: str, attachment_id: str
    ) -> GenieGetMessageQueryResultResponse:
        """Gets the result of the SQL query in a message's query attachment. The result is available only while
        the message status is ``EXECUTING_QUERY`` or ``COMPLETED``.

        :param space_id: str
          Genie space ID
        :param conversation_id: str
          Conversation ID
        :param message_id: str
          Message ID
        :param attachment_id: str
          Attachment ID

        :returns: :class:`GenieGetMessageQueryResultResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}/attachments/{attachment_id}/query-result",
            headers=headers,
        )
        return GenieGetMessageQueryResultResponse.from_dict(res)

    def get_message_query_result(
        self, space_id: str, conversation_id: str, message_id: str
    ) -> GenieGetMessageQueryResultResponse:
        """DEPRECATED: Use [Get Message Attachment Query Result](:method:genie/getmessageattachmentqueryresult)
        instead.

        :param space_id: str
          Genie space ID
        :param conversation_id: str
          Conversation ID
        :param message_id: str
          Message ID

        :returns: :class:`GenieGetMessageQueryResultResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}/query-result",
            headers=headers,
        )
        return GenieGetMessageQueryResultResponse.from_dict(res)

    def get_message_query_result_by_attachment(
        self, space_id: str, conversation_id: str, message_id: str, attachment_id: str
    ) -> GenieGetMessageQueryResultResponse:
        """DEPRECATED: Use [Get Message Attachment Query Result](:method:genie/getmessageattachmentqueryresult)
        instead.

        :param space_id: str
          Genie space ID
        :param conversation_id: str
          Conversation ID
        :param message_id: str
          Message ID
        :param attachment_id: str
          Attachment ID

        :returns: :class:`GenieGetMessageQueryResultResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}/query-result/{attachment_id}",
            headers=headers,
        )
        return GenieGetMessageQueryResultResponse.from_dict(res)

    def get_space(self, space_id: str, *, include_serialized_space: Optional[bool] = None) -> GenieSpace:
        """Get details of a Genie Space.

        :param space_id: str
          The ID associated with the Genie space
        :param include_serialized_space: bool (optional)
          Whether to include the serialized space export in the response. When true, the response also carries
          the configuration ``etag``. Requires at least CAN EDIT permission on the space.

        :returns: :class:`GenieSpace`
        """

        query = {}
        if include_serialized_space is not None:
            query["include_serialized_space"] = include_serialized_space
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/genie/spaces/{space_id}", query=query, headers=headers)
        return GenieSpace.from_dict(res)

    def list_conversation_comments(
        self, space_id: str, conversation_id: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> GenieListConversationCommentsResponse:
        """List all comments across all messages in a conversation.

        :param space_id: str
          The ID associated with the Genie space.
        :param conversation_id: str
          The ID associated with the conversation.
        :param page_size: int (optional)
          Maximum number of comments to return per page.
        :param page_token: str (optional)
          Pagination token for getting the next page of results.

        :returns: :class:`GenieListConversationCommentsResponse`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/list-comments",
            query=query,
            headers=headers,
        )
        return GenieListConversationCommentsResponse.from_dict(res)

    def list_conversation_messages(
        self, space_id: str, conversation_id: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> GenieListConversationMessagesResponse:
        """Lists messages in a chat-mode or agent-mode conversation. Agent-mode messages are returned as
        GenieMessage projections. Use the List conversation items endpoint for the complete reasoning and
        tool-call history.

        :param space_id: str
          The ID associated with the Genie space where the conversation is located
        :param conversation_id: str
          The ID of the conversation to list messages from
        :param page_size: int (optional)
          Maximum number of messages to return per page
        :param page_token: str (optional)
          Token to get the next page of results

        :returns: :class:`GenieListConversationMessagesResponse`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages",
            query=query,
            headers=headers,
        )
        return GenieListConversationMessagesResponse.from_dict(res)

    def list_conversations(
        self,
        space_id: str,
        *,
        include_all: Optional[bool] = None,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> GenieListConversationsResponse:
        """Lists the conversations in a Genie space. By default the list contains only the caller's own
        conversations, ordered by most recent activity. With ``include_all``, it contains every user's
        conversations in the space, ordered by creation time with the newest first.

        :param space_id: str
          The ID of the Genie space to retrieve conversations from.
        :param include_all: bool (optional)
          Include all conversations in the space across all users. Requires at least CAN MANAGE permission on
          the space.
        :param page_size: int (optional)
          Maximum number of conversations to return per page
        :param page_token: str (optional)
          Token to get the next page of results

        :returns: :class:`GenieListConversationsResponse`
        """

        query = {}
        if include_all is not None:
            query["include_all"] = include_all
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/genie/spaces/{space_id}/conversations", query=query, headers=headers)
        return GenieListConversationsResponse.from_dict(res)

    def list_message_comments(
        self,
        space_id: str,
        conversation_id: str,
        message_id: str,
        *,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> GenieListMessageCommentsResponse:
        """List comments on a specific conversation message.

        :param space_id: str
          The ID associated with the Genie space.
        :param conversation_id: str
          The ID associated with the conversation.
        :param message_id: str
          The ID associated with the message.
        :param page_size: int (optional)
          Maximum number of comments to return per page.
        :param page_token: str (optional)
          Pagination token for getting the next page of results.

        :returns: :class:`GenieListMessageCommentsResponse`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}/comments",
            query=query,
            headers=headers,
        )
        return GenieListMessageCommentsResponse.from_dict(res)

    def list_spaces(
        self, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> GenieListSpacesResponse:
        """Lists the Genie spaces that the caller can access, most recently updated first.

        :param page_size: int (optional)
          Maximum number of spaces to return per page
        :param page_token: str (optional)
          Pagination token for getting the next page of results

        :returns: :class:`GenieListSpacesResponse`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", "/api/2.0/genie/spaces", query=query, headers=headers)
        return GenieListSpacesResponse.from_dict(res)

    def send_message_feedback(
        self,
        space_id: str,
        conversation_id: str,
        message_id: str,
        rating: GenieFeedbackRating,
        *,
        comment: Optional[str] = None,
    ):
        """Sends feedback for a message in a chat-mode or agent-mode conversation.

        :param space_id: str
          The ID associated with the Genie space where the message is located.
        :param conversation_id: str
          The ID associated with the conversation.
        :param message_id: str
          The ID associated with the message to provide feedback for.
        :param rating: :class:`GenieFeedbackRating`
          The rating (POSITIVE, NEGATIVE, or NONE).
        :param comment: str (optional)
          Optional text feedback that will be stored as a comment.


        """

        body = {}
        if comment is not None:
            body["comment"] = comment
        if rating is not None:
            body["rating"] = rating.value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do(
            "POST",
            f"/api/2.0/genie/spaces/{space_id}/conversations/{conversation_id}/messages/{message_id}/feedback",
            body=body,
            headers=headers,
        )

    def start_conversation(
        self, space_id: str, content: str, *, enable_visualization: Optional[bool] = None
    ) -> Wait[GenieMessage]:
        """Starts a new chat-mode conversation and sends its first message. The message is processed
        asynchronously. Poll [Get a conversation message](:method:genie/getmessage) until its ``status`` is
        ``COMPLETED``, ``FAILED``, or ``CANCELLED``.

        :param space_id: str
          The ID associated with the Genie space where you want to start a conversation.
        :param content: str
          The text of the message that starts the conversation.
        :param enable_visualization: bool (optional)
          Enable visualization generation.

        :returns:
          Long-running operation waiter for :class:`GenieMessage`.
          See :method:wait_get_message_genie_completed for more details.
        """

        body = {}
        if content is not None:
            body["content"] = content
        if enable_visualization is not None:
            body["enable_visualization"] = enable_visualization
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        op_response = self._api.do(
            "POST", f"/api/2.0/genie/spaces/{space_id}/start-conversation", body=body, headers=headers
        )
        return Wait(
            self.wait_get_message_genie_completed,
            response=GenieStartConversationResponse.from_dict(op_response),
            conversation_id=op_response["conversation_id"],
            message_id=op_response["message_id"],
            space_id=space_id,
        )

    def start_conversation_and_wait(
        self, space_id: str, content: str, *, enable_visualization: Optional[bool] = None, timeout=timedelta(minutes=20)
    ) -> GenieMessage:
        return self.start_conversation(
            content=content, enable_visualization=enable_visualization, space_id=space_id
        ).result(timeout=timeout)

    def trash_space(self, space_id: str):
        """Move a Genie Space to the trash.

        :param space_id: str
          The ID associated with the Genie space to be sent to the trash.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/genie/spaces/{space_id}", headers=headers)

    def update_space(
        self,
        space_id: str,
        *,
        description: Optional[str] = None,
        etag: Optional[str] = None,
        parent_path: Optional[str] = None,
        serialized_space: Optional[str] = None,
        title: Optional[str] = None,
        warehouse_id: Optional[str] = None,
    ) -> GenieSpace:
        """Updates a Genie space. Replaces the whole configuration when ``serialized_space`` is set and changes
        the title, description, warehouse or folder when those fields are set; omitted fields keep their
        current values.

        :param space_id: str
          Genie space ID
        :param description: str (optional)
          New description for the space, up to 16384 bytes.
        :param etag: str (optional)
          ETag returned by a previous GET or UPDATE. When set, the update will fail if the space has been
          modified since. Omit to apply the update unconditionally.
        :param parent_path: str (optional)
          Parent workspace folder path to move this Genie space under.
        :param serialized_space: str (optional)
          New configuration of the space as a JSON string. It replaces the whole configuration; when omitted,
          the current configuration is kept. Start from the value that [Get Genie
          Space](:method:genie/getspace) returns when ``include_serialized_space`` is true. For the JSON
          format and its validation rules, see
          https://docs.databricks.com/aws/en/genie-agents/conversation-api.
        :param title: str (optional)
          New display name for the space. Cannot be empty or contain a slash.
        :param warehouse_id: str (optional)
          ID of the SQL warehouse that runs the queries Genie generates for the space.

        :returns: :class:`GenieSpace`
        """

        body = {}
        if description is not None:
            body["description"] = description
        if etag is not None:
            body["etag"] = etag
        if parent_path is not None:
            body["parent_path"] = parent_path
        if serialized_space is not None:
            body["serialized_space"] = serialized_space
        if title is not None:
            body["title"] = title
        if warehouse_id is not None:
            body["warehouse_id"] = warehouse_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.0/genie/spaces/{space_id}", body=body, headers=headers)
        return GenieSpace.from_dict(res)


class LakeviewAPI:
    """These APIs provide specific management operations for Lakeview dashboards. Generic resource management can
    be done with Workspace API (import, export, get-status, list, delete)."""

    def __init__(self, api_client):
        self._api = api_client

    def create(
        self, dashboard: Dashboard, *, dataset_catalog: Optional[str] = None, dataset_schema: Optional[str] = None
    ) -> Dashboard:
        """Create a draft dashboard.

        :param dashboard: :class:`Dashboard`
        :param dataset_catalog: str (optional)
          Sets the default catalog for all datasets in this dashboard. Does not impact table references that
          use fully qualified catalog names (ex: samples.nyctaxi.trips). Leave blank to keep each dataset’s
          existing configuration.
        :param dataset_schema: str (optional)
          Sets the default schema for all datasets in this dashboard. Does not impact table references that
          use fully qualified schema names (ex: nyctaxi.trips). Leave blank to keep each dataset’s existing
          configuration.

        :returns: :class:`Dashboard`
        """

        body = dashboard.as_dict()
        query = {}
        if dataset_catalog is not None:
            query["dataset_catalog"] = dataset_catalog
        if dataset_schema is not None:
            query["dataset_schema"] = dataset_schema
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/lakeview/dashboards", query=query, body=body, headers=headers)
        return Dashboard.from_dict(res)

    def create_schedule(self, dashboard_id: str, schedule: Schedule) -> Schedule:
        """Creates a schedule for a dashboard. The dashboard must be published before a schedule can be created
        for it.

        Requires the `Databricks SQL access <https://docs.databricks.com/security/auth/entitlements>`__
        entitlement. Grant Databricks SQL access in addition to Workspace access.

        :param dashboard_id: str
          UUID identifying the dashboard to which the schedule belongs.
        :param schedule: :class:`Schedule`
          The schedule to create. A dashboard is limited to 10 schedules.

        :returns: :class:`Schedule`
        """

        body = schedule.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/lakeview/dashboards/{dashboard_id}/schedules", body=body, headers=headers)
        return Schedule.from_dict(res)

    def create_subscription(self, dashboard_id: str, schedule_id: str, subscription: Subscription) -> Subscription:
        """Create schedule subscription. Subscribes a workspace user or a notification destination to the
        schedule, so that it receives a snapshot of the dashboard each time the schedule runs. Subscribing
        yourself requires CAN VIEW permission on the dashboard; subscribing another user or a notification
        destination requires CAN EDIT. On dashboards published without embedded credentials, you can only
        subscribe yourself. If the subscriber is already subscribed to the schedule, the existing subscription
        is returned.

        The caller must be a workspace user with one of the following `entitlements
        <https://docs.databricks.com/security/auth/entitlements>`__: Workspace access, Databricks SQL access,
        or Consumer access.

        Account-level users who are not members of the workspace cannot call this endpoint, even if the
        dashboard has been shared with them.

        :param dashboard_id: str
          UUID identifying the dashboard to which the subscription belongs.
        :param schedule_id: str
          UUID identifying the schedule to which the subscription belongs.
        :param subscription: :class:`Subscription`
          The subscription to create. A schedule is limited to 100 subscriptions.

        :returns: :class:`Subscription`
        """

        body = subscription.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST",
            f"/api/2.0/lakeview/dashboards/{dashboard_id}/schedules/{schedule_id}/subscriptions",
            body=body,
            headers=headers,
        )
        return Subscription.from_dict(res)

    def delete_schedule(self, dashboard_id: str, schedule_id: str, *, etag: Optional[str] = None):
        """Deletes a schedule together with all of its subscriptions.

        Requires the `Databricks SQL access <https://docs.databricks.com/security/auth/entitlements>`__
        entitlement. Grant Databricks SQL access in addition to Workspace access.

        :param dashboard_id: str
          UUID identifying the dashboard to which the schedule belongs.
        :param schedule_id: str
          UUID identifying the schedule.
        :param etag: str (optional)
          The etag for the schedule. Optionally, it can be provided to verify that the schedule has not been
          modified from its last retrieval.


        """

        query = {}
        if etag is not None:
            query["etag"] = etag
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do(
            "DELETE",
            f"/api/2.0/lakeview/dashboards/{dashboard_id}/schedules/{schedule_id}",
            query=query,
            headers=headers,
        )

    def delete_subscription(
        self, dashboard_id: str, schedule_id: str, subscription_id: str, *, etag: Optional[str] = None
    ):
        """Delete schedule subscription. The subscriber receives no further snapshots from the schedule. Deleting
        your own subscription requires CAN VIEW permission on the dashboard; deleting another user's or a
        notification destination's subscription requires CAN EDIT.

        The caller must be a workspace user with one of the following `entitlements
        <https://docs.databricks.com/security/auth/entitlements>`__: Workspace access, Databricks SQL access,
        or Consumer access.

        Account-level users who are not members of the workspace cannot call this endpoint, even if the
        dashboard has been shared with them.

        :param dashboard_id: str
          UUID identifying the dashboard to which the subscription belongs.
        :param schedule_id: str
          UUID identifying the schedule to which the subscription belongs.
        :param subscription_id: str
          UUID identifying the subscription.
        :param etag: str (optional)
          The etag of the subscription, as returned when it was read. If it is provided and no longer matches,
          the request fails with ABORTED and the subscription is not deleted.


        """

        query = {}
        if etag is not None:
            query["etag"] = etag
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do(
            "DELETE",
            f"/api/2.0/lakeview/dashboards/{dashboard_id}/schedules/{schedule_id}/subscriptions/{subscription_id}",
            query=query,
            headers=headers,
        )

    def get(self, dashboard_id: str) -> Dashboard:
        """Get a draft dashboard.

        :param dashboard_id: str
          UUID identifying the dashboard.

        :returns: :class:`Dashboard`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/lakeview/dashboards/{dashboard_id}", headers=headers)
        return Dashboard.from_dict(res)

    def get_published(self, dashboard_id: str) -> PublishedDashboard:
        """Get the current published dashboard. The request fails with NOT_FOUND if the dashboard has never been
        published or has been unpublished.

        The caller must be a workspace user with one of the following entitlements: Workspace access,
        Databricks SQL access, or Consumer access.

        Account-level users who are not members of the workspace cannot call this endpoint, even if the
        dashboard has been shared with them.

        :param dashboard_id: str
          UUID identifying the published dashboard.

        :returns: :class:`PublishedDashboard`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/lakeview/dashboards/{dashboard_id}/published", headers=headers)
        return PublishedDashboard.from_dict(res)

    def get_schedule(self, dashboard_id: str, schedule_id: str) -> Schedule:
        """Get dashboard schedule.

        The caller must be a workspace user with one of the following `entitlements
        <https://docs.databricks.com/security/auth/entitlements>`__: Workspace access, Databricks SQL access,
        or Consumer access.

        Account-level users who are not members of the workspace cannot call this endpoint, even if the
        dashboard has been shared with them.

        :param dashboard_id: str
          UUID identifying the dashboard to which the schedule belongs.
        :param schedule_id: str
          UUID identifying the schedule.

        :returns: :class:`Schedule`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET", f"/api/2.0/lakeview/dashboards/{dashboard_id}/schedules/{schedule_id}", headers=headers
        )
        return Schedule.from_dict(res)

    def get_subscription(self, dashboard_id: str, schedule_id: str, subscription_id: str) -> Subscription:
        """Get schedule subscription.

        The caller must be a workspace user with one of the following `entitlements
        <https://docs.databricks.com/security/auth/entitlements>`__: Workspace access, Databricks SQL access,
        or Consumer access.

        Account-level users who are not members of the workspace cannot call this endpoint, even if the
        dashboard has been shared with them.

        :param dashboard_id: str
          UUID identifying the dashboard to which the subscription belongs.
        :param schedule_id: str
          UUID identifying the schedule to which the subscription belongs.
        :param subscription_id: str
          UUID identifying the subscription.

        :returns: :class:`Subscription`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/lakeview/dashboards/{dashboard_id}/schedules/{schedule_id}/subscriptions/{subscription_id}",
            headers=headers,
        )
        return Subscription.from_dict(res)

    def list(
        self,
        *,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
        show_trashed: Optional[bool] = None,
        view: Optional[DashboardView] = None,
    ) -> Iterator[Dashboard]:
        """List the dashboards that the caller can view. Each entry carries summary metadata only; use Get
        dashboard to retrieve a dashboard's full definition.

        :param page_size: int (optional)
          The number of dashboards to return per page.
        :param page_token: str (optional)
          A page token, received from a previous ``ListDashboards`` call. This token can be used to retrieve
          the subsequent page.
        :param show_trashed: bool (optional)
          The flag to include dashboards located in the trash. If unspecified, only active dashboards will be
          returned.
        :param view: :class:`DashboardView` (optional)
          ``DASHBOARD_VIEW_BASIC`` only includes summary metadata from the dashboard.

        :returns: Iterator over :class:`Dashboard`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        if show_trashed is not None:
            query["show_trashed"] = show_trashed
        if view is not None:
            query["view"] = view.value
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.0/lakeview/dashboards", query=query, headers=headers)
            if "dashboards" in json:
                for v in json["dashboards"]:
                    yield Dashboard.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_schedules(
        self, dashboard_id: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[Schedule]:
        """List dashboard schedules.

        The caller must be a workspace user with one of the following `entitlements
        <https://docs.databricks.com/security/auth/entitlements>`__: Workspace access, Databricks SQL access,
        or Consumer access.

        Account-level users who are not members of the workspace cannot call this endpoint, even if the
        dashboard has been shared with them.

        :param dashboard_id: str
          UUID identifying the dashboard to which the schedules belong.
        :param page_size: int (optional)
          The number of schedules to return per page.
        :param page_token: str (optional)
          A page token, received from a previous ``ListSchedules`` call. Use this to retrieve the subsequent
          page.

        :returns: Iterator over :class:`Schedule`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do(
                "GET", f"/api/2.0/lakeview/dashboards/{dashboard_id}/schedules", query=query, headers=headers
            )
            if "schedules" in json:
                for v in json["schedules"]:
                    yield Schedule.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_subscriptions(
        self, dashboard_id: str, schedule_id: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[Subscription]:
        """List schedule subscriptions.

        The caller must be a workspace user with one of the following `entitlements
        <https://docs.databricks.com/security/auth/entitlements>`__: Workspace access, Databricks SQL access,
        or Consumer access.

        Account-level users who are not members of the workspace cannot call this endpoint, even if the
        dashboard has been shared with them.

        :param dashboard_id: str
          UUID identifying the dashboard to which the subscriptions belong.
        :param schedule_id: str
          UUID identifying the schedule to which the subscriptions belong.
        :param page_size: int (optional)
          The number of subscriptions to return per page.
        :param page_token: str (optional)
          A page token, received from a previous ``ListSubscriptions`` call. Use this to retrieve the
          subsequent page.

        :returns: Iterator over :class:`Subscription`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do(
                "GET",
                f"/api/2.0/lakeview/dashboards/{dashboard_id}/schedules/{schedule_id}/subscriptions",
                query=query,
                headers=headers,
            )
            if "subscriptions" in json:
                for v in json["subscriptions"]:
                    yield Subscription.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def migrate(
        self,
        source_dashboard_id: str,
        *,
        display_name: Optional[str] = None,
        parent_path: Optional[str] = None,
        update_parameter_syntax: Optional[bool] = None,
    ) -> Dashboard:
        """Deprecated: Legacy dashboard migration is no longer supported. Use Lakeview (AI/BI) dashboards
        instead.

        :param source_dashboard_id: str
          UUID of the dashboard to be migrated.
        :param display_name: str (optional)
          Display name for the new Lakeview dashboard.
        :param parent_path: str (optional)
          The workspace path of the folder to contain the migrated Lakeview dashboard.
        :param update_parameter_syntax: bool (optional)
          Flag to indicate if mustache parameter syntax ({{ param }}) should be auto-updated to named syntax
          (:param) when converting datasets in the dashboard.

        :returns: :class:`Dashboard`
        """

        body = {}
        if display_name is not None:
            body["display_name"] = display_name
        if parent_path is not None:
            body["parent_path"] = parent_path
        if source_dashboard_id is not None:
            body["source_dashboard_id"] = source_dashboard_id
        if update_parameter_syntax is not None:
            body["update_parameter_syntax"] = update_parameter_syntax
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/lakeview/dashboards/migrate", body=body, headers=headers)
        return Dashboard.from_dict(res)

    def publish(
        self, dashboard_id: str, *, embed_credentials: Optional[bool] = None, warehouse_id: Optional[str] = None
    ) -> PublishedDashboard:
        """Publish the current draft dashboard.

        :param dashboard_id: str
          UUID identifying the dashboard to be published.
        :param embed_credentials: bool (optional)
          Flag to indicate if the publisher's credentials should be embedded in the published dashboard. These
          embedded credentials will be used to execute the published dashboard's queries.
        :param warehouse_id: str (optional)
          The ID of the warehouse that can be used to override the warehouse which was set in the draft.

        :returns: :class:`PublishedDashboard`
        """

        body = {}
        if embed_credentials is not None:
            body["embed_credentials"] = embed_credentials
        if warehouse_id is not None:
            body["warehouse_id"] = warehouse_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/lakeview/dashboards/{dashboard_id}/published", body=body, headers=headers)
        return PublishedDashboard.from_dict(res)

    def revert(self, dashboard_id: str, *, etag: Optional[str] = None) -> RevertDashboardResponse:
        """Revert a dashboard's definition in draft mode to the last published version. The draft's datasets,
        pages and widgets are replaced with those of the current published version, and the updated draft is
        returned. The dashboard must have been published at least once; the published version itself is not
        changed.

        :param dashboard_id: str
          UUID identifying the dashboard.
        :param etag: str (optional)
          The etag of the draft dashboard, as returned by the get dashboard API. When provided, the request
          fails with ABORTED if the draft has been modified since that etag was read.

        :returns: :class:`RevertDashboardResponse`
        """

        body = {}
        if etag is not None:
            body["etag"] = etag
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/lakeview/dashboards/{dashboard_id}/revert", body=body, headers=headers)
        return RevertDashboardResponse.from_dict(res)

    def trash(self, dashboard_id: str):
        """Trash a dashboard.

        :param dashboard_id: str
          UUID identifying the dashboard.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/lakeview/dashboards/{dashboard_id}", headers=headers)

    def unpublish(self, dashboard_id: str):
        """Unpublish the dashboard. This deletes the published version, so viewers can no longer open it, and
        pauses the dashboard's schedules. The draft is not changed; publish it again to make the dashboard
        available to viewers.

        :param dashboard_id: str
          UUID identifying the published dashboard.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/lakeview/dashboards/{dashboard_id}/published", headers=headers)

    def update(
        self,
        dashboard_id: str,
        dashboard: Dashboard,
        *,
        dataset_catalog: Optional[str] = None,
        dataset_schema: Optional[str] = None,
    ) -> Dashboard:
        """Update a draft dashboard.

        :param dashboard_id: str
          UUID identifying the dashboard.
        :param dashboard: :class:`Dashboard`
        :param dataset_catalog: str (optional)
          Sets the default catalog for all datasets in this dashboard. Does not impact table references that
          use fully qualified catalog names (ex: samples.nyctaxi.trips). Leave blank to keep each dataset’s
          existing configuration.
        :param dataset_schema: str (optional)
          Sets the default schema for all datasets in this dashboard. Does not impact table references that
          use fully qualified schema names (ex: nyctaxi.trips). Leave blank to keep each dataset’s existing
          configuration.

        :returns: :class:`Dashboard`
        """

        body = dashboard.as_dict()
        query = {}
        if dataset_catalog is not None:
            query["dataset_catalog"] = dataset_catalog
        if dataset_schema is not None:
            query["dataset_schema"] = dataset_schema
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH", f"/api/2.0/lakeview/dashboards/{dashboard_id}", query=query, body=body, headers=headers
        )
        return Dashboard.from_dict(res)

    def update_schedule(self, dashboard_id: str, schedule_id: str, schedule: Schedule) -> Schedule:
        """Updates a schedule. The request body replaces the stored schedule, so fields omitted from the body are
        reset to their defaults.

        Requires the `Databricks SQL access <https://docs.databricks.com/security/auth/entitlements>`__
        entitlement. Grant Databricks SQL access in addition to Workspace access.

        :param dashboard_id: str
          UUID identifying the dashboard to which the schedule belongs.
        :param schedule_id: str
          UUID identifying the schedule.
        :param schedule: :class:`Schedule`
          The schedule to update.

        :returns: :class:`Schedule`
        """

        body = schedule.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PUT", f"/api/2.0/lakeview/dashboards/{dashboard_id}/schedules/{schedule_id}", body=body, headers=headers
        )
        return Schedule.from_dict(res)


class LakeviewEmbeddedAPI:
    """Token-based Lakeview APIs for embedding dashboards in external applications."""

    def __init__(self, api_client):
        self._api = api_client

    def get_published_dashboard_token_info(
        self,
        dashboard_id: str,
        *,
        external_value: Optional[str] = None,
        external_viewer_id: Optional[str] = None,
        serving_endpoint_ids: Optional[List[str]] = None,
    ) -> GetPublishedDashboardTokenInfoResponse:
        """Get the OAuth scope and authorization details needed to mint a token that is scoped to viewing the
        published dashboard, for example to embed it in an external application. Pass the response fields,
        with ``authorization_details`` serialized as a JSON string, to the workspace OAuth token endpoint with
        the ``client_credentials`` grant to mint the token. See `Embedding for external users
        <https://docs.databricks.com/dashboards/share/embedding/external-embed>`__.

        The caller must be a workspace user with one of the following entitlements: Workspace access,
        Databricks SQL access, or Consumer access.

        Account-level users who are not members of the workspace cannot call this endpoint, even if the
        dashboard has been shared with them.

        :param dashboard_id: str
          UUID identifying the published dashboard.
        :param external_value: str (optional)
          Value to carry in the token for this viewer, such as a tenant or region key. Dashboard dataset
          queries can reference it as ``__aibi_external_value`` to filter data per viewer. The combined size
          of ``external_value`` and ``external_viewer_id`` must be less than 1 KB.
        :param external_viewer_id: str (optional)
          Identifier of the viewer in the external application. It is recorded in dashboard audit logs, so it
          should be unique per viewer and must not contain personally identifiable information.
        :param serving_endpoint_ids: List[str] (optional)
          IDs of the serving endpoints that the dashboard's datasets query, such as through ``ai_query``. For
          each ID, the response's ``authorization_details`` include a grant that lets the minted token query
          that endpoint. Only dashboards published with individual data permissions need this field.
          Dashboards published with shared data permissions query endpoints with the publisher's credentials,
          so omit this field for those dashboards.

          Each ID is the 32-character ``id`` field returned by ``GET /api/2.0/serving-endpoints/{name}``.
          Foundation Model API endpoints don't have an ID and don't need to be listed. Repeat the query
          parameter once per ID. Duplicate IDs count once, and at most 10 distinct IDs are allowed.

          The service principal that mints the token must have ``CAN_QUERY`` on every listed endpoint, or the
          OAuth token request fails. Set this field from your server's configuration, not from viewer input.

        :returns: :class:`GetPublishedDashboardTokenInfoResponse`
        """

        query = {}
        if external_value is not None:
            query["external_value"] = external_value
        if external_viewer_id is not None:
            query["external_viewer_id"] = external_viewer_id
        if serving_endpoint_ids is not None:
            query["serving_endpoint_ids"] = [v for v in serving_endpoint_ids]
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET", f"/api/2.0/lakeview/dashboards/{dashboard_id}/published/tokeninfo", query=query, headers=headers
        )
        return GetPublishedDashboardTokenInfoResponse.from_dict(res)
