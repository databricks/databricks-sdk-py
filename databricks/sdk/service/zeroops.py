# Code generated from OpenAPI specs by Databricks SDK Generator. DO NOT EDIT.
# ruff: noqa: F811, F841
# F401 is intentionally NOT covered: `make fmt` uses `ruff check --fix-only`
# to strip the fat-import header below; ignoring F401 would defeat that.

from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Any, Iterator, Optional

from google.protobuf.timestamp_pb2 import Timestamp

import logging

from databricks.sdk.service._internal import (
    _enum,
    _from_dict,
    _repeated_dict,
    _repeated_enum,
    _timestamp,
)
from databricks.sdk.common.types.fieldmask import FieldMask


_LOG = logging.getLogger("databricks.sdk")


# all definitions in this file are in alphabetical order


@dataclass
class AllAccessibleSelector:
    """Selects all eligible assets that the agent's execution identity can access, limited to the
    specified resource types."""

    resource_types: Optional[List[AllAccessibleSelectorResourceType]] = None
    """Asset types to select. If empty, selects every type supported by this selector, including types
    added in the future. Specify types to restrict selection to that set. Duplicate and unsupported
    values are invalid."""

    def as_dict(self) -> dict:
        """Serializes the AllAccessibleSelector into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.resource_types:
            body["resource_types"] = [v.value for v in self.resource_types]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AllAccessibleSelector into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.resource_types:
            body["resource_types"] = self.resource_types
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AllAccessibleSelector:
        """Deserializes the AllAccessibleSelector from a dictionary."""
        return cls(resource_types=_repeated_enum(d, "resource_types", AllAccessibleSelectorResourceType))


class AllAccessibleSelectorResourceType(Enum):
    """Asset types that support selection by visibility."""

    JOB = "JOB"


@dataclass
class EventSubscription:
    """Receivers to notify when one type of ZeroOps event occurs."""

    event_type: NotificationEventType
    """The event that triggers notifications."""

    receivers: List[Receiver]
    """A list of 1 to 25 unique notification destinations. To stop notifying everyone about this event
    type, remove its entry."""

    def as_dict(self) -> dict:
        """Serializes the EventSubscription into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.event_type is not None:
            body["event_type"] = self.event_type.value
        if self.receivers:
            body["receivers"] = [v.as_dict() for v in self.receivers]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EventSubscription into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.event_type is not None:
            body["event_type"] = self.event_type
        if self.receivers:
            body["receivers"] = self.receivers
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EventSubscription:
        """Deserializes the EventSubscription from a dictionary."""
        return cls(
            event_type=_enum(d, "event_type", NotificationEventType), receivers=_repeated_dict(d, "receivers", Receiver)
        )


@dataclass
class ExcludeAssetSelector:
    """Identifies assets to exclude from monitoring."""

    job_id: Optional[str] = None
    """ID of a job to exclude. Supports up to 100 job exclusions per scope."""

    def as_dict(self) -> dict:
        """Serializes the ExcludeAssetSelector into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.job_id is not None:
            body["job_id"] = self.job_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExcludeAssetSelector into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.job_id is not None:
            body["job_id"] = self.job_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExcludeAssetSelector:
        """Deserializes the ExcludeAssetSelector from a dictionary."""
        return cls(job_id=d.get("job_id", None))


@dataclass
class ExecutionIdentity:
    """The user or service principal whose permissions the agent uses to investigate issues."""

    service_principal_name: Optional[str] = None
    """Service principal application ID (UUID)."""

    user_name: Optional[str] = None
    """Workspace user's email address."""

    def as_dict(self) -> dict:
        """Serializes the ExecutionIdentity into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.service_principal_name is not None:
            body["service_principal_name"] = self.service_principal_name
        if self.user_name is not None:
            body["user_name"] = self.user_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExecutionIdentity into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.service_principal_name is not None:
            body["service_principal_name"] = self.service_principal_name
        if self.user_name is not None:
            body["user_name"] = self.user_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExecutionIdentity:
        """Deserializes the ExecutionIdentity from a dictionary."""
        return cls(service_principal_name=d.get("service_principal_name", None), user_name=d.get("user_name", None))


@dataclass
class GetZeroOpsAgentPermissionLevelsResponse:
    permission_levels: Optional[List[ZeroOpsAgentPermissionsDescription]] = None
    """Specific permission levels"""

    def as_dict(self) -> dict:
        """Serializes the GetZeroOpsAgentPermissionLevelsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.permission_levels:
            body["permission_levels"] = [v.as_dict() for v in self.permission_levels]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetZeroOpsAgentPermissionLevelsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.permission_levels:
            body["permission_levels"] = self.permission_levels
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetZeroOpsAgentPermissionLevelsResponse:
        """Deserializes the GetZeroOpsAgentPermissionLevelsResponse from a dictionary."""
        return cls(permission_levels=_repeated_dict(d, "permission_levels", ZeroOpsAgentPermissionsDescription))


@dataclass
class IncludeAssetSelector:
    """A rule identifying assets whose health ZeroOps should maintain."""

    all_accessible: Optional[AllAccessibleSelector] = None
    """Selects assets that the agent's execution identity can access (for example, assets on which the
    identity has the ``CAN_VIEW`` permission level, or all assets if the execution identity has
    admin privileges). Supports one all-accessible selector per scope list."""

    job_id: Optional[str] = None
    """ID of a job to monitor. Supports up to 100 job selectors per scope list. Use other selectors,
    such as ``tag``, to monitor more jobs."""

    owner: Optional[OwnerSelector] = None
    """Selects assets owned by the specified identity. Supports one owner selector per scope list."""

    run_as: Optional[RunAsSelector] = None
    """Selects assets running as this identity. Supports up to 10 run-as selectors per scope list."""

    schema: Optional[str] = None
    """Fully qualified name of a Unity Catalog schema whose tables the agent monitors, in the format
    ``catalog.schema``. Supports up to 500 schema selectors per scope list.
    
    Newly added schemas must be accessible to the caller and have Data Quality Monitoring (DQM)
    enabled. This API does not enable DQM. Without DQM, ZeroOps cannot detect data quality issues in
    the schema."""

    tag: Optional[TagSelector] = None
    """Selects assets carrying this tag. Supports up to 10 tag selectors per scope list."""

    def as_dict(self) -> dict:
        """Serializes the IncludeAssetSelector into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.all_accessible:
            body["all_accessible"] = self.all_accessible.as_dict()
        if self.job_id is not None:
            body["job_id"] = self.job_id
        if self.owner:
            body["owner"] = self.owner.as_dict()
        if self.run_as:
            body["run_as"] = self.run_as.as_dict()
        if self.schema is not None:
            body["schema"] = self.schema
        if self.tag:
            body["tag"] = self.tag.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IncludeAssetSelector into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.all_accessible:
            body["all_accessible"] = self.all_accessible
        if self.job_id is not None:
            body["job_id"] = self.job_id
        if self.owner:
            body["owner"] = self.owner
        if self.run_as:
            body["run_as"] = self.run_as
        if self.schema is not None:
            body["schema"] = self.schema
        if self.tag:
            body["tag"] = self.tag
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IncludeAssetSelector:
        """Deserializes the IncludeAssetSelector from a dictionary."""
        return cls(
            all_accessible=_from_dict(d, "all_accessible", AllAccessibleSelector),
            job_id=d.get("job_id", None),
            owner=_from_dict(d, "owner", OwnerSelector),
            run_as=_from_dict(d, "run_as", RunAsSelector),
            schema=d.get("schema", None),
            tag=_from_dict(d, "tag", TagSelector),
        )


@dataclass
class ListZeroOpsAgentsResponse:
    """A page of ZeroOps Agents the caller can view, with a token for the next page."""

    next_page_token: Optional[str] = None
    """Pass this token as ``page_token`` in the next request to continue listing. At most 4,096 ASCII
    characters. Empty only when there are no more results."""

    zero_ops_agents: Optional[List[ZeroOpsAgent]] = None
    """Agents with their full configuration. Result order is not guaranteed."""

    def as_dict(self) -> dict:
        """Serializes the ListZeroOpsAgentsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.zero_ops_agents:
            body["zero_ops_agents"] = [v.as_dict() for v in self.zero_ops_agents]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListZeroOpsAgentsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.zero_ops_agents:
            body["zero_ops_agents"] = self.zero_ops_agents
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListZeroOpsAgentsResponse:
        """Deserializes the ListZeroOpsAgentsResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            zero_ops_agents=_repeated_dict(d, "zero_ops_agents", ZeroOpsAgent),
        )


class NotificationEventType(Enum):
    """ZeroOps events that can trigger notifications."""

    ZERO_OPS_NEW_INSIGHT = "ZERO_OPS_NEW_INSIGHT"


@dataclass
class OwnerSelector:
    """Selects assets owned by a particular user or service principal. Ownership selection does not
    change the agent's execution identity."""

    resource_types: Optional[List[OwnerSelectorResourceType]] = None
    """Asset types to select. If empty, selects every type supported by this selector, including types
    added in the future. Specify types to restrict selection to that set. Duplicate and unsupported
    values are invalid."""

    service_principal_name: Optional[str] = None
    """Service principal application ID (UUID)."""

    user_name: Optional[str] = None
    """Workspace user's email address, at most 320 characters."""

    def as_dict(self) -> dict:
        """Serializes the OwnerSelector into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.resource_types:
            body["resource_types"] = [v.value for v in self.resource_types]
        if self.service_principal_name is not None:
            body["service_principal_name"] = self.service_principal_name
        if self.user_name is not None:
            body["user_name"] = self.user_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OwnerSelector into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.resource_types:
            body["resource_types"] = self.resource_types
        if self.service_principal_name is not None:
            body["service_principal_name"] = self.service_principal_name
        if self.user_name is not None:
            body["user_name"] = self.user_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OwnerSelector:
        """Deserializes the OwnerSelector from a dictionary."""
        return cls(
            resource_types=_repeated_enum(d, "resource_types", OwnerSelectorResourceType),
            service_principal_name=d.get("service_principal_name", None),
            user_name=d.get("user_name", None),
        )


class OwnerSelectorResourceType(Enum):
    """Asset types that support owner selection."""

    JOB = "JOB"


@dataclass
class Receiver:
    """A destination for ZeroOps notifications."""

    destination_id: Optional[str] = None
    """ID of an existing notification destination the caller is allowed to use."""

    def as_dict(self) -> dict:
        """Serializes the Receiver into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.destination_id is not None:
            body["destination_id"] = self.destination_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Receiver into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.destination_id is not None:
            body["destination_id"] = self.destination_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Receiver:
        """Deserializes the Receiver from a dictionary."""
        return cls(destination_id=d.get("destination_id", None))


@dataclass
class RunAsSelector:
    """Selects assets configured to run as a particular user or service principal."""

    resource_types: Optional[List[RunAsSelectorResourceType]] = None
    """Asset types to select. If empty, selects every type supported by this selector, including types
    added in the future. Specify types to restrict selection to that set. Duplicate and unsupported
    values are rejected."""

    service_principal_name: Optional[str] = None
    """Service principal application ID (UUID)."""

    user_name: Optional[str] = None
    """Workspace user's email address, at most 320 characters."""

    def as_dict(self) -> dict:
        """Serializes the RunAsSelector into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.resource_types:
            body["resource_types"] = [v.value for v in self.resource_types]
        if self.service_principal_name is not None:
            body["service_principal_name"] = self.service_principal_name
        if self.user_name is not None:
            body["user_name"] = self.user_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RunAsSelector into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.resource_types:
            body["resource_types"] = self.resource_types
        if self.service_principal_name is not None:
            body["service_principal_name"] = self.service_principal_name
        if self.user_name is not None:
            body["user_name"] = self.user_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RunAsSelector:
        """Deserializes the RunAsSelector from a dictionary."""
        return cls(
            resource_types=_repeated_enum(d, "resource_types", RunAsSelectorResourceType),
            service_principal_name=d.get("service_principal_name", None),
            user_name=d.get("user_name", None),
        )


class RunAsSelectorResourceType(Enum):
    """Asset types that have a run-as identity."""

    JOB = "JOB"


@dataclass
class TagSelector:
    """Selects assets with a matching tag. Keys and values are case-sensitive. Surrounding whitespace
    is removed when the agent is saved. Equivalent tag rules are rejected as duplicates. An unset
    value and an empty value are treated as equivalent."""

    key: str
    """Specifies the tag key, which must contain 1-127 characters."""

    resource_types: Optional[List[TagSelectorResourceType]] = None
    """Asset types to select. If empty, selects every type supported by this selector, including types
    added in the future. Specify types to restrict selection to that set. Duplicate and unsupported
    values are rejected."""

    value: Optional[str] = None
    """Specifies the tag value, which can contain at most 256 characters. If the value is unset or
    empty, the selector matches any value for the specified key."""

    def as_dict(self) -> dict:
        """Serializes the TagSelector into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.resource_types:
            body["resource_types"] = [v.value for v in self.resource_types]
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TagSelector into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.resource_types:
            body["resource_types"] = self.resource_types
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TagSelector:
        """Deserializes the TagSelector from a dictionary."""
        return cls(
            key=d.get("key", None),
            resource_types=_repeated_enum(d, "resource_types", TagSelectorResourceType),
            value=d.get("value", None),
        )


class TagSelectorResourceType(Enum):
    """Asset types that support selection by tag."""

    JOB = "JOB"


@dataclass
class ZeroOpsAgent:
    """Genie ZeroOps Agents run in the background to maintain jobs and other Databricks resources. They
    discover issues, investigate root causes, and propose fixes to keep data and AI assets healthy.

    A ZeroOps Agent defines which assets to monitor, which identity to use when investigating
    issues, and other maintenance settings."""

    display_name: str
    """User-provided display name for the agent, between 1 and 63 Unicode characters. Must not be
    blank. Does not need to be unique. May be unset on existing agents."""

    automatic_maintenance: Optional[ZeroOpsAgentAutomaticMaintenance] = None
    """Configures automatic maintenance. This field must be explicitly set.
    
    Automatic maintenance is coming soon. ``BASIC_RETRY_ONLY`` will not trigger retries yet."""

    create_time: Optional[Timestamp] = None
    """Time the agent was created, in UTC."""

    custom_instructions_path: Optional[str] = None
    """Path to a workspace file containing custom instructions for the agent.
    
    Custom instructions may contain guidance for the agent, such as "Treat failures in development
    jobs as low priority."
    
    Paths must start with ``/Workspace/``, for example, ``/Workspace/Shared/zero_ops``. Backslashes
    and ``.`` or ``..`` path segments are not supported."""

    description: Optional[str] = None
    """User-provided description of the agent, at most 1,024 Unicode characters. May be empty."""

    name: Optional[str] = None
    """The agent's immutable resource name, in the format ``agents/{zero_ops_agent_id}``. Ignored when
    creating an agent; identifies the agent when updating it."""

    pause_status: Optional[ZeroOpsAgentPauseStatus] = None
    """Controls whether the agent investigates new issues. When unspecified, the behavior defaults to
    ``UNPAUSED``. If the agent was previously unpaused, pausing it does not automatically disable
    data quality monitoring for referenced schemas."""

    run_as: Optional[ExecutionIdentity] = None
    """The identity used to investigate issues. Create requests and update requests that change this
    field must set it to the caller or to a service principal for which the caller has the
    ``CAN_USE`` permission. Update requests that resend the unchanged identity don't require this
    permission.
    
    The agent can monitor assets and query data only if the ``run_as`` identity can access them."""

    scope: Optional[ZeroOpsAgentScope] = None
    """Rules defining which assets the agent monitors. If the scope is omitted or its inclusion list is
    empty, the agent does not monitor any assets. When determining the scope, all "include" rules
    are applied first, and then all "exclude" rules are applied afterwards."""

    update_time: Optional[Timestamp] = None
    """Time the agent configuration last changed, in UTC."""

    def as_dict(self) -> dict:
        """Serializes the ZeroOpsAgent into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.automatic_maintenance:
            body["automatic_maintenance"] = self.automatic_maintenance.as_dict()
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.custom_instructions_path is not None:
            body["custom_instructions_path"] = self.custom_instructions_path
        if self.description is not None:
            body["description"] = self.description
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.name is not None:
            body["name"] = self.name
        if self.pause_status is not None:
            body["pause_status"] = self.pause_status.value
        if self.run_as:
            body["run_as"] = self.run_as.as_dict()
        if self.scope:
            body["scope"] = self.scope.as_dict()
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ZeroOpsAgent into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.automatic_maintenance:
            body["automatic_maintenance"] = self.automatic_maintenance
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.custom_instructions_path is not None:
            body["custom_instructions_path"] = self.custom_instructions_path
        if self.description is not None:
            body["description"] = self.description
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.name is not None:
            body["name"] = self.name
        if self.pause_status is not None:
            body["pause_status"] = self.pause_status
        if self.run_as:
            body["run_as"] = self.run_as
        if self.scope:
            body["scope"] = self.scope
        if self.update_time is not None:
            body["update_time"] = self.update_time
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ZeroOpsAgent:
        """Deserializes the ZeroOpsAgent from a dictionary."""
        return cls(
            automatic_maintenance=_from_dict(d, "automatic_maintenance", ZeroOpsAgentAutomaticMaintenance),
            create_time=_timestamp(d, "create_time"),
            custom_instructions_path=d.get("custom_instructions_path", None),
            description=d.get("description", None),
            display_name=d.get("display_name", None),
            name=d.get("name", None),
            pause_status=_enum(d, "pause_status", ZeroOpsAgentPauseStatus),
            run_as=_from_dict(d, "run_as", ExecutionIdentity),
            scope=_from_dict(d, "scope", ZeroOpsAgentScope),
            update_time=_timestamp(d, "update_time"),
        )


@dataclass
class ZeroOpsAgentAccessControlRequest:
    group_name: Optional[str] = None
    """name of the group"""

    permission_level: Optional[ZeroOpsAgentPermissionLevel] = None

    service_principal_name: Optional[str] = None
    """application ID of a service principal"""

    user_name: Optional[str] = None
    """name of the user"""

    def as_dict(self) -> dict:
        """Serializes the ZeroOpsAgentAccessControlRequest into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.group_name is not None:
            body["group_name"] = self.group_name
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level.value
        if self.service_principal_name is not None:
            body["service_principal_name"] = self.service_principal_name
        if self.user_name is not None:
            body["user_name"] = self.user_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ZeroOpsAgentAccessControlRequest into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.group_name is not None:
            body["group_name"] = self.group_name
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level
        if self.service_principal_name is not None:
            body["service_principal_name"] = self.service_principal_name
        if self.user_name is not None:
            body["user_name"] = self.user_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ZeroOpsAgentAccessControlRequest:
        """Deserializes the ZeroOpsAgentAccessControlRequest from a dictionary."""
        return cls(
            group_name=d.get("group_name", None),
            permission_level=_enum(d, "permission_level", ZeroOpsAgentPermissionLevel),
            service_principal_name=d.get("service_principal_name", None),
            user_name=d.get("user_name", None),
        )


@dataclass
class ZeroOpsAgentAccessControlResponse:
    all_permissions: Optional[List[ZeroOpsAgentPermission]] = None
    """All permissions."""

    display_name: Optional[str] = None
    """Display name of the user or service principal."""

    group_name: Optional[str] = None
    """name of the group"""

    service_principal_name: Optional[str] = None
    """Name of the service principal."""

    user_name: Optional[str] = None
    """name of the user"""

    def as_dict(self) -> dict:
        """Serializes the ZeroOpsAgentAccessControlResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.all_permissions:
            body["all_permissions"] = [v.as_dict() for v in self.all_permissions]
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.group_name is not None:
            body["group_name"] = self.group_name
        if self.service_principal_name is not None:
            body["service_principal_name"] = self.service_principal_name
        if self.user_name is not None:
            body["user_name"] = self.user_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ZeroOpsAgentAccessControlResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.all_permissions:
            body["all_permissions"] = self.all_permissions
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.group_name is not None:
            body["group_name"] = self.group_name
        if self.service_principal_name is not None:
            body["service_principal_name"] = self.service_principal_name
        if self.user_name is not None:
            body["user_name"] = self.user_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ZeroOpsAgentAccessControlResponse:
        """Deserializes the ZeroOpsAgentAccessControlResponse from a dictionary."""
        return cls(
            all_permissions=_repeated_dict(d, "all_permissions", ZeroOpsAgentPermission),
            display_name=d.get("display_name", None),
            group_name=d.get("group_name", None),
            service_principal_name=d.get("service_principal_name", None),
            user_name=d.get("user_name", None),
        )


@dataclass
class ZeroOpsAgentAutomaticMaintenance:
    """Controls which maintenance actions the agent may take automatically."""

    mode: Optional[ZeroOpsAgentAutomaticMaintenanceMode] = None
    """Controls which maintenance actions the agent may take automatically. This field must be
    explicitly set.
    
    Automatic maintenance is coming soon. ``BASIC_RETRY_ONLY`` will not trigger retries yet."""

    def as_dict(self) -> dict:
        """Serializes the ZeroOpsAgentAutomaticMaintenance into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.mode is not None:
            body["mode"] = self.mode.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ZeroOpsAgentAutomaticMaintenance into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.mode is not None:
            body["mode"] = self.mode
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ZeroOpsAgentAutomaticMaintenance:
        """Deserializes the ZeroOpsAgentAutomaticMaintenance from a dictionary."""
        return cls(mode=_enum(d, "mode", ZeroOpsAgentAutomaticMaintenanceMode))


class ZeroOpsAgentAutomaticMaintenanceMode(Enum):
    """Controls which maintenance actions the agent may take automatically. A mode must be explicitly
    set."""

    BASIC_RETRY_ONLY = "BASIC_RETRY_ONLY"
    NO_AUTOMATIC_MAINTENANCE = "NO_AUTOMATIC_MAINTENANCE"


@dataclass
class ZeroOpsAgentNotificationSubscription:
    """Configures who receives notifications for each ZeroOps event type. Each agent has one
    notification subscription resource, initially with no receivers configured."""

    event_subscriptions: Optional[List[EventSubscription]] = None
    """Receivers for each event type. Each event type may appear only once. An empty list disables
    notifications."""

    name: Optional[str] = None
    """The notification subscription's resource name, in the format
    ``agents/{zero_ops_agent_id}/notificationSubscription``."""

    def as_dict(self) -> dict:
        """Serializes the ZeroOpsAgentNotificationSubscription into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.event_subscriptions:
            body["event_subscriptions"] = [v.as_dict() for v in self.event_subscriptions]
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ZeroOpsAgentNotificationSubscription into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.event_subscriptions:
            body["event_subscriptions"] = self.event_subscriptions
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ZeroOpsAgentNotificationSubscription:
        """Deserializes the ZeroOpsAgentNotificationSubscription from a dictionary."""
        return cls(
            event_subscriptions=_repeated_dict(d, "event_subscriptions", EventSubscription), name=d.get("name", None)
        )


class ZeroOpsAgentPauseStatus(Enum):
    """Controls whether the agent investigates new issues."""

    PAUSED = "PAUSED"
    UNPAUSED = "UNPAUSED"


@dataclass
class ZeroOpsAgentPermission:
    inherited: Optional[bool] = None

    inherited_from_object: Optional[List[str]] = None

    permission_level: Optional[ZeroOpsAgentPermissionLevel] = None

    def as_dict(self) -> dict:
        """Serializes the ZeroOpsAgentPermission into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.inherited is not None:
            body["inherited"] = self.inherited
        if self.inherited_from_object:
            body["inherited_from_object"] = [v for v in self.inherited_from_object]
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ZeroOpsAgentPermission into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.inherited is not None:
            body["inherited"] = self.inherited
        if self.inherited_from_object:
            body["inherited_from_object"] = self.inherited_from_object
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ZeroOpsAgentPermission:
        """Deserializes the ZeroOpsAgentPermission from a dictionary."""
        return cls(
            inherited=d.get("inherited", None),
            inherited_from_object=d.get("inherited_from_object", None),
            permission_level=_enum(d, "permission_level", ZeroOpsAgentPermissionLevel),
        )


class ZeroOpsAgentPermissionLevel(Enum):
    """Permission level"""

    CAN_MANAGE = "CAN_MANAGE"
    CAN_MANAGE_INSIGHTS = "CAN_MANAGE_INSIGHTS"
    CAN_VIEW = "CAN_VIEW"


@dataclass
class ZeroOpsAgentPermissions:
    access_control_list: Optional[List[ZeroOpsAgentAccessControlResponse]] = None

    object_id: Optional[str] = None

    object_type: Optional[str] = None

    def as_dict(self) -> dict:
        """Serializes the ZeroOpsAgentPermissions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_control_list:
            body["access_control_list"] = [v.as_dict() for v in self.access_control_list]
        if self.object_id is not None:
            body["object_id"] = self.object_id
        if self.object_type is not None:
            body["object_type"] = self.object_type
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ZeroOpsAgentPermissions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_control_list:
            body["access_control_list"] = self.access_control_list
        if self.object_id is not None:
            body["object_id"] = self.object_id
        if self.object_type is not None:
            body["object_type"] = self.object_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ZeroOpsAgentPermissions:
        """Deserializes the ZeroOpsAgentPermissions from a dictionary."""
        return cls(
            access_control_list=_repeated_dict(d, "access_control_list", ZeroOpsAgentAccessControlResponse),
            object_id=d.get("object_id", None),
            object_type=d.get("object_type", None),
        )


@dataclass
class ZeroOpsAgentPermissionsDescription:
    description: Optional[str] = None

    permission_level: Optional[ZeroOpsAgentPermissionLevel] = None

    def as_dict(self) -> dict:
        """Serializes the ZeroOpsAgentPermissionsDescription into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.description is not None:
            body["description"] = self.description
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ZeroOpsAgentPermissionsDescription into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.description is not None:
            body["description"] = self.description
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ZeroOpsAgentPermissionsDescription:
        """Deserializes the ZeroOpsAgentPermissionsDescription from a dictionary."""
        return cls(
            description=d.get("description", None),
            permission_level=_enum(d, "permission_level", ZeroOpsAgentPermissionLevel),
        )


@dataclass
class ZeroOpsAgentScope:
    """Defines which assets are monitored by a ZeroOps Agent. An asset is selected when it matches any
    inclusion selector and no exclusion selector. The agent can monitor only eligible assets
    accessible to its execution identity.

    All selectors are limited to assets in the agent's workspace or its attached Unity Catalog
    metastore."""

    exclude: Optional[List[ExcludeAssetSelector]] = None
    """Assets to exclude by ID, even if an inclusion rule matches."""

    include: Optional[List[IncludeAssetSelector]] = None
    """Rules that select assets to monitor. An asset can match any rule in this list; an empty list
    selects no assets."""

    def as_dict(self) -> dict:
        """Serializes the ZeroOpsAgentScope into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.exclude:
            body["exclude"] = [v.as_dict() for v in self.exclude]
        if self.include:
            body["include"] = [v.as_dict() for v in self.include]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ZeroOpsAgentScope into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.exclude:
            body["exclude"] = self.exclude
        if self.include:
            body["include"] = self.include
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ZeroOpsAgentScope:
        """Deserializes the ZeroOpsAgentScope from a dictionary."""
        return cls(
            exclude=_repeated_dict(d, "exclude", ExcludeAssetSelector),
            include=_repeated_dict(d, "include", IncludeAssetSelector),
        )


class ZeroOpsAPI:
    """Manage Genie ZeroOps Agents. ZeroOps Agents run in the background to discover issues, investigate root
    causes, and propose fixes to keep data and AI assets healthy."""

    def __init__(self, api_client):
        self._api = api_client

    def create_zero_ops_agent(
        self, zero_ops_agent: ZeroOpsAgent, *, zero_ops_agent_id: Optional[str] = None
    ) -> ZeroOpsAgent:
        """Creates a ZeroOps Agent with the specified monitoring configuration. The creator receives the
        ``CAN_MANAGE`` permission. New agents have no notifications configured.

        To make creation idempotent, specify ``zero_ops_agent_id`` and reuse it on retries. If an agent with
        that ID already exists, the request fails and leaves the agent unchanged. If you omit the ID, a retry
        can create another agent.

        The agent must run as the caller or as a service principal on which the caller has the ``CAN_USE``
        permission.

        :param zero_ops_agent: :class:`ZeroOpsAgent`
          The configuration for the new agent. Its ``name`` and output-only fields are ignored.
        :param zero_ops_agent_id: str (optional)
          Optional client-chosen ID: 1-63 lowercase ASCII letters, digits, or hyphens; for example,
          ``daily-monitor`` produces ``agents/daily-monitor``. If you omit the ID, the server generates one.
          If the ID is already in use, the API returns either ``ALREADY_EXISTS`` or
          ``RESOURCE_ALREADY_EXISTS``.

        :returns: :class:`ZeroOpsAgent`
        """

        body = zero_ops_agent.as_dict()
        query = {}
        if zero_ops_agent_id is not None:
            query["zero_ops_agent_id"] = zero_ops_agent_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/zero-ops/v1/agents", query=query, body=body, headers=headers)
        return ZeroOpsAgent.from_dict(res)

    def delete_zero_ops_agent(self, name: str):
        """Removes a ZeroOps Agent. Its insights will no longer be available. Monitored assets are unaffected.

        The caller must have the ``CAN_MANAGE`` permission on the agent to call this API.

        :param name: str
          The agent to remove, identified by its resource name: ``agents/{zero_ops_agent_id}``.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/zero-ops/v1/{name}", headers=headers)

    def get_permission_levels(self, agent_id: str) -> GetZeroOpsAgentPermissionLevelsResponse:
        """Gets the permission levels that a user can have on an object.

        :param agent_id: str
          The ZeroOps agent for which to get or manage permissions.

        :returns: :class:`GetZeroOpsAgentPermissionLevelsResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/permissions/zero-ops-agents/{agent_id}/permissionLevels", headers=headers)
        return GetZeroOpsAgentPermissionLevelsResponse.from_dict(res)

    def get_permissions(self, agent_id: str) -> ZeroOpsAgentPermissions:
        """Gets the permissions of a ZeroOps agent. ZeroOps agents can inherit permissions from their root
        object.

        :param agent_id: str
          The ZeroOps agent for which to get or manage permissions.

        :returns: :class:`ZeroOpsAgentPermissions`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/permissions/zero-ops-agents/{agent_id}", headers=headers)
        return ZeroOpsAgentPermissions.from_dict(res)

    def get_zero_ops_agent(self, name: str) -> ZeroOpsAgent:
        """Retrieves details for a single ZeroOps Agent. The caller must have the ``CAN_VIEW`` permission level
        or higher on the agent.

        :param name: str
          The agent to retrieve, identified by its resource name: ``agents/{zero_ops_agent_id}``.

        :returns: :class:`ZeroOpsAgent`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/zero-ops/v1/{name}", headers=headers)
        return ZeroOpsAgent.from_dict(res)

    def get_zero_ops_agent_notification_subscription(self, name: str) -> ZeroOpsAgentNotificationSubscription:
        """Retrieves the notification subscription of a ZeroOps Agent. The caller must have the ``CAN_VIEW``
        permission level or higher on the agent.

        :param name: str
          The notification subscription to retrieve, identified by the resource name
          ``agents/{zero_ops_agent_id}/notificationSubscription``.

        :returns: :class:`ZeroOpsAgentNotificationSubscription`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/zero-ops/v1/{name}", headers=headers)
        return ZeroOpsAgentNotificationSubscription.from_dict(res)

    def list_zero_ops_agents(
        self, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[ZeroOpsAgent]:
        """Lists ZeroOps Agents the caller can view (``CAN_VIEW`` permission level or higher). Result order may
        vary between listings. Following ``next_page_token`` through all pages returns every agent that
        remains visible throughout the listing.

        :param page_size: int (optional)
          Maximum number of agents to return. If ``page_size`` is omitted or set to 0, the default is 20.
          Values greater than 20 are reduced to 20; negative values return ``INVALID_PARAMETER_VALUE``. The
          service may return fewer results, including zero, with a next-page token.
        :param page_token: str (optional)
          The ``next_page_token`` returned by the previous list response. Omit it to retrieve the first page.
          Tokens are opaque and at most 4,096 ASCII characters. Use the same workspace, caller, and request
          parameters; only ``page_size`` may change. Invalid or expired tokens return
          ``INVALID_PARAMETER_VALUE``; restart listing without a token. Tokens grant no access.

        :returns: Iterator over :class:`ZeroOpsAgent`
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
            json = self._api.do("GET", "/api/zero-ops/v1/agents", query=query, headers=headers)
            if "zero_ops_agents" in json:
                for v in json["zero_ops_agents"]:
                    yield ZeroOpsAgent.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def set_permissions(
        self, agent_id: str, *, access_control_list: Optional[List[ZeroOpsAgentAccessControlRequest]] = None
    ) -> ZeroOpsAgentPermissions:
        """Sets permissions on an object, replacing existing permissions if they exist. Deletes all direct
        permissions if none are specified. Objects can inherit permissions from their root object.

        :param agent_id: str
          The ZeroOps agent for which to get or manage permissions.
        :param access_control_list: List[:class:`ZeroOpsAgentAccessControlRequest`] (optional)

        :returns: :class:`ZeroOpsAgentPermissions`
        """

        body = {}
        if access_control_list is not None:
            body["access_control_list"] = [v.as_dict() for v in access_control_list]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PUT", f"/api/2.0/permissions/zero-ops-agents/{agent_id}", body=body, headers=headers)
        return ZeroOpsAgentPermissions.from_dict(res)

    def update_permissions(
        self, agent_id: str, *, access_control_list: Optional[List[ZeroOpsAgentAccessControlRequest]] = None
    ) -> ZeroOpsAgentPermissions:
        """Updates the permissions on a ZeroOps agent. ZeroOps agents can inherit permissions from their root
        object.

        :param agent_id: str
          The ZeroOps agent for which to get or manage permissions.
        :param access_control_list: List[:class:`ZeroOpsAgentAccessControlRequest`] (optional)

        :returns: :class:`ZeroOpsAgentPermissions`
        """

        body = {}
        if access_control_list is not None:
            body["access_control_list"] = [v.as_dict() for v in access_control_list]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.0/permissions/zero-ops-agents/{agent_id}", body=body, headers=headers)
        return ZeroOpsAgentPermissions.from_dict(res)

    def update_zero_ops_agent(self, name: str, zero_ops_agent: ZeroOpsAgent, update_mask: FieldMask) -> ZeroOpsAgent:
        """Updates the configuration of a ZeroOps Agent. Set ``update_mask`` to the fields to change, or ``*`` to
        replace all mutable configuration. Changes are atomic.

        The caller must have the ``CAN_MANAGE`` permission on the agent. A request that changes ``run_as``
        must set it to the caller or to a service principal on which the caller has the ``CAN_USE``
        permission. Requests that update other fields, including ones that resend the unchanged ``run_as``,
        don't validate ``run_as``, so any user with the ``CAN_MANAGE`` permission on the agent can make them.

        :param name: str
          The agent's immutable resource name, in the format ``agents/{zero_ops_agent_id}``. Ignored when
          creating an agent; identifies the agent when updating it.
        :param zero_ops_agent: :class:`ZeroOpsAgent`
          The agent configuration with the desired changes. Set ``name`` to identify the existing agent and
          ``update_mask`` to select the fields to update.
        :param update_mask: FieldMask
          Required, non-empty paths relative to ``ZeroOpsAgent``. Supports ``*`` for full replacement of
          mutable configuration. Repeated fields are replaced as a whole. If an optional field is included in
          ``update_mask`` but omitted from the request, it is cleared. Fields outside the mask are unchanged.
          Output-only fields and their paths are ignored. Unknown fields, unknown paths, and identifier
          changes return ``INVALID_PARAMETER_VALUE``.

          Required configuration must remain valid after the update. Existing ``job_id`` and ``schema``
          selectors that reference deleted or inaccessible assets don't block updates, including when the
          client sends an updated scope. New references are rejected if the asset doesn't exist or the caller
          doesn't have access to it. Note that if the run-as identity loses access to an asset, the agent
          won't investigate any new issues with that asset, even if it remains in scope.

        :returns: :class:`ZeroOpsAgent`
        """

        body = zero_ops_agent.as_dict()
        query = {}
        if update_mask is not None:
            query["update_mask"] = update_mask.ToJsonString()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/zero-ops/v1/{name}", query=query, body=body, headers=headers)
        return ZeroOpsAgent.from_dict(res)

    def update_zero_ops_agent_notification_subscription(
        self,
        name: str,
        zero_ops_agent_notification_subscription: ZeroOpsAgentNotificationSubscription,
        update_mask: FieldMask,
    ) -> ZeroOpsAgentNotificationSubscription:
        """Updates the notification subscription of a ZeroOps Agent. Replaces all event-to-receiver mappings. An
        empty list disables notifications.

        The caller must have the ``CAN_MANAGE`` permission on the agent and permission to use each
        notification destination.

        :param name: str
          The notification subscription's resource name, in the format
          ``agents/{zero_ops_agent_id}/notificationSubscription``.
        :param zero_ops_agent_notification_subscription: :class:`ZeroOpsAgentNotificationSubscription`
          The complete notification subscription. Set ``name`` to identify the agent's notification
          subscription. An empty ``event_subscriptions`` list disables notifications.
        :param update_mask: FieldMask
          Must be ``*`` or ``event_subscriptions``. Either replaces the whole ``event_subscriptions`` list.

        :returns: :class:`ZeroOpsAgentNotificationSubscription`
        """

        body = zero_ops_agent_notification_subscription.as_dict()
        query = {}
        if update_mask is not None:
            query["update_mask"] = update_mask.ToJsonString()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/zero-ops/v1/{name}", query=query, body=body, headers=headers)
        return ZeroOpsAgentNotificationSubscription.from_dict(res)
