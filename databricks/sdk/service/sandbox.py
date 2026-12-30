# Code generated from OpenAPI specs by Databricks SDK Generator. DO NOT EDIT.
# ruff: noqa: F811, F841
# F401 is intentionally NOT covered: `make fmt` uses `ruff check --fix-only`
# to strip the fat-import header below; ignoring F401 would defeat that.

from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Any, Iterator, Optional, BinaryIO

from google.protobuf.duration_pb2 import Duration
from google.protobuf.timestamp_pb2 import Timestamp

import logging

from databricks.sdk.service._internal import (
    _duration,
    _enum,
    _from_dict,
    _int64,
    _repeated_dict,
    _timestamp,
)
from databricks.sdk.common.types.fieldmask import FieldMask


_LOG = logging.getLogger("databricks.sdk")


# all definitions in this file are in alphabetical order


@dataclass
class Command:
    """A single command execution."""

    args: Optional[List[str]] = None
    """Arguments passed to the program."""

    cmd: Optional[str] = None
    """The program that was executed."""

    command_id: Optional[str] = None
    """Stable identifier for this command."""

    exit_code: Optional[int] = None
    """Process exit code. Only present when finished is true and the process exited normally (not
    killed by signal or failed to start)."""

    finished: Optional[bool] = None
    """Whether the command has finished executing."""

    pid: Optional[int] = None
    """PID of the spawned process. Absent if the process failed to start."""

    def as_dict(self) -> dict:
        """Serializes the Command into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.args:
            body["args"] = [v for v in self.args]
        if self.cmd is not None:
            body["cmd"] = self.cmd
        if self.command_id is not None:
            body["command_id"] = self.command_id
        if self.exit_code is not None:
            body["exit_code"] = self.exit_code
        if self.finished is not None:
            body["finished"] = self.finished
        if self.pid is not None:
            body["pid"] = self.pid
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Command into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.args:
            body["args"] = self.args
        if self.cmd is not None:
            body["cmd"] = self.cmd
        if self.command_id is not None:
            body["command_id"] = self.command_id
        if self.exit_code is not None:
            body["exit_code"] = self.exit_code
        if self.finished is not None:
            body["finished"] = self.finished
        if self.pid is not None:
            body["pid"] = self.pid
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Command:
        """Deserializes the Command from a dictionary."""
        return cls(
            args=d.get("args", None),
            cmd=d.get("cmd", None),
            command_id=d.get("command_id", None),
            exit_code=d.get("exit_code", None),
            finished=d.get("finished", None),
            pid=_int64(d, "pid"),
        )


@dataclass
class ComputeSpec:
    cpu: Optional[float] = None
    """Number of vCPUs, set at creation. See `compute sizes
    <https://docs.databricks.com/en/compute/serverless/sandbox#compute-size>`__."""

    inactivity_timeout: Optional[Duration] = None
    """Idle time after which the sandbox is automatically stopped. Unset or 0 disables inactivity
    auto-stop. Otherwise the minimum is 30s; shorter and negative values are rejected. Can be
    changed on an existing sandbox with UpdateSandbox."""

    memory_mib: Optional[int] = None
    """Memory in MiB, set at creation. See `compute sizes
    <https://docs.databricks.com/en/compute/serverless/sandbox#compute-size>`__."""

    def as_dict(self) -> dict:
        """Serializes the ComputeSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.cpu is not None:
            body["cpu"] = self.cpu
        if self.inactivity_timeout is not None:
            body["inactivity_timeout"] = self.inactivity_timeout.ToJsonString()
        if self.memory_mib is not None:
            body["memory_mib"] = self.memory_mib
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ComputeSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.cpu is not None:
            body["cpu"] = self.cpu
        if self.inactivity_timeout is not None:
            body["inactivity_timeout"] = self.inactivity_timeout
        if self.memory_mib is not None:
            body["memory_mib"] = self.memory_mib
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ComputeSpec:
        """Deserializes the ComputeSpec from a dictionary."""
        return cls(
            cpu=d.get("cpu", None),
            inactivity_timeout=_duration(d, "inactivity_timeout"),
            memory_mib=d.get("memory_mib", None),
        )


@dataclass
class CreateDirectoryResponse:
    """Confirms that the requested directory exists."""

    def as_dict(self) -> dict:
        """Serializes the CreateDirectoryResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateDirectoryResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateDirectoryResponse:
        """Deserializes the CreateDirectoryResponse from a dictionary."""
        return cls()


@dataclass
class DeletePathResponse:
    """Confirms that the requested path is absent."""

    def as_dict(self) -> dict:
        """Serializes the DeletePathResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeletePathResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeletePathResponse:
        """Deserializes the DeletePathResponse from a dictionary."""
        return cls()


@dataclass
class DownloadFileResponse:
    accept_ranges: Optional[str] = None
    """The supported range unit: bytes."""

    content_length: Optional[int] = None
    """The length of the response body in bytes."""

    content_range: Optional[str] = None
    """The returned byte range and full file length, for a partial response."""

    content_type: Optional[str] = None
    """The media type of the response body: application/octet-stream."""

    contents: Optional[BinaryIO] = None

    etag: Optional[str] = None
    """The entity tag used for conditional requests."""

    last_modified: Optional[str] = None
    """The modification time as an HTTP-date, when representable."""

    def as_dict(self) -> dict:
        """Serializes the DownloadFileResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.accept_ranges is not None:
            body["Accept-Ranges"] = self.accept_ranges
        if self.content_length is not None:
            body["Content-Length"] = self.content_length
        if self.content_range is not None:
            body["Content-Range"] = self.content_range
        if self.content_type is not None:
            body["Content-Type"] = self.content_type
        if self.contents:
            body["contents"] = self.contents
        if self.etag is not None:
            body["etag"] = self.etag
        if self.last_modified is not None:
            body["Last-Modified"] = self.last_modified
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DownloadFileResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.accept_ranges is not None:
            body["Accept-Ranges"] = self.accept_ranges
        if self.content_length is not None:
            body["Content-Length"] = self.content_length
        if self.content_range is not None:
            body["Content-Range"] = self.content_range
        if self.content_type is not None:
            body["Content-Type"] = self.content_type
        if self.contents:
            body["contents"] = self.contents
        if self.etag is not None:
            body["etag"] = self.etag
        if self.last_modified is not None:
            body["Last-Modified"] = self.last_modified
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DownloadFileResponse:
        """Deserializes the DownloadFileResponse from a dictionary."""
        return cls(
            accept_ranges=d.get("Accept-Ranges", None),
            content_length=_int64(d, "Content-Length"),
            content_range=d.get("Content-Range", None),
            content_type=d.get("Content-Type", None),
            contents=d.get("contents", None),
            etag=d.get("etag", None),
            last_modified=d.get("Last-Modified", None),
        )


@dataclass
class EnvironmentSpec:
    image_uri: Optional[str] = None
    """The Unity Catalog container image to run the sandbox from, in the form
    ``catalog.schema.artifact:tag``, or ``catalog.schema.artifact@sha256:<digest>`` to pin an exact
    version. When omitted, the sandbox runs the default sandbox image. See `custom images
    <https://docs.databricks.com/en/compute/serverless/sandbox-custom-image>`__."""

    def as_dict(self) -> dict:
        """Serializes the EnvironmentSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.image_uri is not None:
            body["image_uri"] = self.image_uri
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EnvironmentSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.image_uri is not None:
            body["image_uri"] = self.image_uri
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EnvironmentSpec:
        """Deserializes the EnvironmentSpec from a dictionary."""
        return cls(image_uri=d.get("image_uri", None))


class ExecuteCommandStatus(Enum):
    """Terminal status of a command execution."""

    EXECUTE_COMMAND_STATUS_COMPLETED = "EXECUTE_COMMAND_STATUS_COMPLETED"
    EXECUTE_COMMAND_STATUS_FAILED = "EXECUTE_COMMAND_STATUS_FAILED"
    EXECUTE_COMMAND_STATUS_TIMED_OUT = "EXECUTE_COMMAND_STATUS_TIMED_OUT"


@dataclass
class ExecuteCommandSyncResponse:
    """Result of a completed unary command execution: captured output, exit code, and terminal status."""

    command_id: Optional[str] = None
    """Identifier for this execution, for correlation (for example in ListCommands)."""

    exit_code: Optional[int] = None
    """Process exit code. Unset for signal termination (e.g. TIMED_OUT) or failure to start (FAILED)."""

    status: Optional[ExecuteCommandStatus] = None
    """Terminal status of the command execution. Always set on a successful response; never
    ``EXECUTE_COMMAND_STATUS_UNSPECIFIED``."""

    stderr: Optional[str] = None
    """Captured standard error, with the same UTF-8 semantics as ``stdout``."""

    stdout: Optional[str] = None
    """Captured standard output as UTF-8 text. Invalid UTF-8 bytes are replaced with the Unicode
    replacement character (U+FFFD)."""

    truncated: Optional[bool] = None
    """True if any output was omitted. Stdout and stderr each retain at most 512 KiB, independently."""

    def as_dict(self) -> dict:
        """Serializes the ExecuteCommandSyncResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.command_id is not None:
            body["command_id"] = self.command_id
        if self.exit_code is not None:
            body["exit_code"] = self.exit_code
        if self.status is not None:
            body["status"] = self.status.value
        if self.stderr is not None:
            body["stderr"] = self.stderr
        if self.stdout is not None:
            body["stdout"] = self.stdout
        if self.truncated is not None:
            body["truncated"] = self.truncated
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExecuteCommandSyncResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.command_id is not None:
            body["command_id"] = self.command_id
        if self.exit_code is not None:
            body["exit_code"] = self.exit_code
        if self.status is not None:
            body["status"] = self.status
        if self.stderr is not None:
            body["stderr"] = self.stderr
        if self.stdout is not None:
            body["stdout"] = self.stdout
        if self.truncated is not None:
            body["truncated"] = self.truncated
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExecuteCommandSyncResponse:
        """Deserializes the ExecuteCommandSyncResponse from a dictionary."""
        return cls(
            command_id=d.get("command_id", None),
            exit_code=d.get("exit_code", None),
            status=_enum(d, "status", ExecuteCommandStatus),
            stderr=d.get("stderr", None),
            stdout=d.get("stdout", None),
            truncated=d.get("truncated", None),
        )


@dataclass
class GetMetadataResponse:
    """Contains metadata for the requested path without following its final symlink."""

    file: Optional[SandboxFileInfo] = None

    def as_dict(self) -> dict:
        """Serializes the GetMetadataResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.file:
            body["file"] = self.file.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetMetadataResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.file:
            body["file"] = self.file
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetMetadataResponse:
        """Deserializes the GetMetadataResponse from a dictionary."""
        return cls(file=_from_dict(d, "file", SandboxFileInfo))


@dataclass
class IdentitySpec:
    """Identity configuration for the sandbox: the credentials/tokens it is provisioned with."""

    api_scopes: Optional[List[str]] = None
    """API scopes for the sandbox's workspace access token, such as ``sql`` or ``workspace``. Each
    scope must already be in your token. The sandbox mounts ``/Workspace`` only if the list includes
    ``workspace``, and ``/Volumes`` only if it includes ``unity-catalog``. Supported only for
    Lakebox sandboxes. This setting is fixed when the sandbox is created."""

    def as_dict(self) -> dict:
        """Serializes the IdentitySpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.api_scopes:
            body["api_scopes"] = [v for v in self.api_scopes]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IdentitySpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.api_scopes:
            body["api_scopes"] = self.api_scopes
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IdentitySpec:
        """Deserializes the IdentitySpec from a dictionary."""
        return cls(api_scopes=d.get("api_scopes", None))


@dataclass
class ListCommandsResponse:
    """Response listing tracked command executions."""

    commands: Optional[List[Command]] = None
    """Commands in this page of results."""

    next_page_token: Optional[str] = None
    """Token to retrieve the next page. Empty when there are no more results. To list every command,
    repeat the request with ``page_token`` set to this value until it is empty."""

    def as_dict(self) -> dict:
        """Serializes the ListCommandsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.commands:
            body["commands"] = [v.as_dict() for v in self.commands]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListCommandsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.commands:
            body["commands"] = self.commands
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListCommandsResponse:
        """Deserializes the ListCommandsResponse from a dictionary."""
        return cls(commands=_repeated_dict(d, "commands", Command), next_page_token=d.get("next_page_token", None))


@dataclass
class ListDirectoryContentsResponse:
    """Contains a page of immediate directory entries and an optional continuation token. An empty
    token marks the final page. Pages reflect concurrent directory changes."""

    contents: Optional[List[SandboxFileInfo]] = None

    next_page_token: Optional[str] = None
    """Token for the next page. Empty on the final page."""

    def as_dict(self) -> dict:
        """Serializes the ListDirectoryContentsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.contents:
            body["contents"] = [v.as_dict() for v in self.contents]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListDirectoryContentsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.contents:
            body["contents"] = self.contents
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListDirectoryContentsResponse:
        """Deserializes the ListDirectoryContentsResponse from a dictionary."""
        return cls(
            contents=_repeated_dict(d, "contents", SandboxFileInfo), next_page_token=d.get("next_page_token", None)
        )


@dataclass
class ListSandboxesResponse:
    """A list of Sandboxes."""

    next_page_token: Optional[str] = None
    """Token for retrieving the next page of results. Empty when there are no more results."""

    sandboxes: Optional[List[Sandbox]] = None
    """Sandboxes in this page of results."""

    def as_dict(self) -> dict:
        """Serializes the ListSandboxesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.sandboxes:
            body["sandboxes"] = [v.as_dict() for v in self.sandboxes]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListSandboxesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.sandboxes:
            body["sandboxes"] = self.sandboxes
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListSandboxesResponse:
        """Deserializes the ListSandboxesResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), sandboxes=_repeated_dict(d, "sandboxes", Sandbox))


@dataclass
class NetworkSpec:
    """Network configuration for the sandbox."""

    def as_dict(self) -> dict:
        """Serializes the NetworkSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the NetworkSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> NetworkSpec:
        """Deserializes the NetworkSpec from a dictionary."""
        return cls()


@dataclass
class RenamePathResponse:
    """Confirms that the sandbox path was renamed."""

    def as_dict(self) -> dict:
        """Serializes the RenamePathResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RenamePathResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RenamePathResponse:
        """Deserializes the RenamePathResponse from a dictionary."""
        return cls()


@dataclass
class Sandbox:
    """An isolated environment for running code. See `Databricks Sandbox
    <https://docs.databricks.com/en/compute/serverless/sandbox>`__."""

    create_time: Optional[Timestamp] = None
    """Output only. The creation time of the sandbox."""

    display_name: Optional[str] = None
    """Human-readable display label for the sandbox. At most 256 characters."""

    metadata: Optional[SandboxMetadata] = None
    """Tags and other metadata associated with the sandbox."""

    name: Optional[str] = None
    """The sandbox resource name, in the form ``sandboxes/{sandbox_id}``. Derived from ``sandbox_id``;
    any value supplied in a create or update request body is ignored."""

    spec: Optional[SandboxSpec] = None
    """The desired configuration of the sandbox, supplied by the caller at creation time."""

    status: Optional[SandboxStatus] = None
    """The observed runtime state of the sandbox, populated by the server."""

    update_time: Optional[Timestamp] = None
    """Output only. The last update time of the sandbox metadata and spec."""

    def as_dict(self) -> dict:
        """Serializes the Sandbox into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.metadata:
            body["metadata"] = self.metadata.as_dict()
        if self.name is not None:
            body["name"] = self.name
        if self.spec:
            body["spec"] = self.spec.as_dict()
        if self.status:
            body["status"] = self.status.as_dict()
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Sandbox into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.metadata:
            body["metadata"] = self.metadata
        if self.name is not None:
            body["name"] = self.name
        if self.spec:
            body["spec"] = self.spec
        if self.status:
            body["status"] = self.status
        if self.update_time is not None:
            body["update_time"] = self.update_time
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Sandbox:
        """Deserializes the Sandbox from a dictionary."""
        return cls(
            create_time=_timestamp(d, "create_time"),
            display_name=d.get("display_name", None),
            metadata=_from_dict(d, "metadata", SandboxMetadata),
            name=d.get("name", None),
            spec=_from_dict(d, "spec", SandboxSpec),
            status=_from_dict(d, "status", SandboxStatus),
            update_time=_timestamp(d, "update_time"),
        )


@dataclass
class SandboxFileInfo:
    """Metadata for a sandbox filesystem entry, describing a final symlink itself."""

    file_type: Optional[SandboxFileType] = None
    """Type of the entry. A symlink is reported as a symlink, not as the type of its target."""

    group: Optional[str] = None
    """Name of the owning group, or the numeric group ID when the sandbox has no name for it."""

    mode: Optional[int] = None
    """Permission bits of the entry as an integer, for example 420 for ``0644``."""

    modify_time: Optional[Timestamp] = None
    """Last modification time of the entry itself, not of a symlink's target. Nanosecond precision is
    preserved on the wire."""

    name: Optional[str] = None
    """Final component of the entry's path."""

    owner: Optional[str] = None
    """Name of the owning user, or the numeric user ID when the sandbox has no name for it."""

    path: Optional[str] = None
    """Absolute path of the entry."""

    permissions: Optional[str] = None
    """Type and permissions in ``ls -l`` form, for example ``-rw-r--r--``."""

    size: Optional[int] = None
    """Size of the entry in bytes."""

    symlink_target: Optional[str] = None
    """Target of a symlink, as stored in the link. Set only for symlinks."""

    def as_dict(self) -> dict:
        """Serializes the SandboxFileInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.file_type is not None:
            body["file_type"] = self.file_type.value
        if self.group is not None:
            body["group"] = self.group
        if self.mode is not None:
            body["mode"] = self.mode
        if self.modify_time is not None:
            body["modify_time"] = self.modify_time.ToJsonString()
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.path is not None:
            body["path"] = self.path
        if self.permissions is not None:
            body["permissions"] = self.permissions
        if self.size is not None:
            body["size"] = self.size
        if self.symlink_target is not None:
            body["symlink_target"] = self.symlink_target
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SandboxFileInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.file_type is not None:
            body["file_type"] = self.file_type
        if self.group is not None:
            body["group"] = self.group
        if self.mode is not None:
            body["mode"] = self.mode
        if self.modify_time is not None:
            body["modify_time"] = self.modify_time
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.path is not None:
            body["path"] = self.path
        if self.permissions is not None:
            body["permissions"] = self.permissions
        if self.size is not None:
            body["size"] = self.size
        if self.symlink_target is not None:
            body["symlink_target"] = self.symlink_target
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SandboxFileInfo:
        """Deserializes the SandboxFileInfo from a dictionary."""
        return cls(
            file_type=_enum(d, "file_type", SandboxFileType),
            group=d.get("group", None),
            mode=d.get("mode", None),
            modify_time=_timestamp(d, "modify_time"),
            name=d.get("name", None),
            owner=d.get("owner", None),
            path=d.get("path", None),
            permissions=d.get("permissions", None),
            size=_int64(d, "size"),
            symlink_target=d.get("symlink_target", None),
        )


class SandboxFileType(Enum):
    """Type of a sandbox filesystem entry without following its final symlink."""

    SANDBOX_FILE_TYPE_DIRECTORY = "SANDBOX_FILE_TYPE_DIRECTORY"
    SANDBOX_FILE_TYPE_FILE = "SANDBOX_FILE_TYPE_FILE"
    SANDBOX_FILE_TYPE_OTHER = "SANDBOX_FILE_TYPE_OTHER"
    SANDBOX_FILE_TYPE_SYMLINK = "SANDBOX_FILE_TYPE_SYMLINK"


@dataclass
class SandboxMetadata:
    """Metadata associated with a sandbox."""

    custom_tags: Optional[Dict[str, str]] = None
    """Key-value tags associated with the sandbox. Supports up to 54 tags. Keys must be between 1 and
    512 characters, and values must not exceed 256 characters."""

    def as_dict(self) -> dict:
        """Serializes the SandboxMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.custom_tags:
            body["custom_tags"] = self.custom_tags
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SandboxMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.custom_tags:
            body["custom_tags"] = self.custom_tags
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SandboxMetadata:
        """Deserializes the SandboxMetadata from a dictionary."""
        return cls(custom_tags=d.get("custom_tags", None))


@dataclass
class SandboxSpec:
    compute: Optional[ComputeSpec] = None
    """Compute settings requested for the sandbox, such as the inactivity timeout."""

    environment: Optional[EnvironmentSpec] = None
    """Software environment for the sandbox, such as the container image it runs."""

    identity: Optional[IdentitySpec] = None
    """The sandbox's Databricks credentials. Omit this field to give the sandbox a workspace access
    token with your permissions. List ``api_scopes`` to limit that token to specific APIs. Set it
    with no ``api_scopes`` for a sandbox with no Databricks credentials. This setting is fixed when
    the sandbox is created."""

    network: Optional[NetworkSpec] = None
    """Network configuration requested for the sandbox."""

    storage: Optional[StorageSpec] = None
    """Persistence configuration requested for the sandbox at creation time."""

    def as_dict(self) -> dict:
        """Serializes the SandboxSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.compute:
            body["compute"] = self.compute.as_dict()
        if self.environment:
            body["environment"] = self.environment.as_dict()
        if self.identity:
            body["identity"] = self.identity.as_dict()
        if self.network:
            body["network"] = self.network.as_dict()
        if self.storage:
            body["storage"] = self.storage.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SandboxSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.compute:
            body["compute"] = self.compute
        if self.environment:
            body["environment"] = self.environment
        if self.identity:
            body["identity"] = self.identity
        if self.network:
            body["network"] = self.network
        if self.storage:
            body["storage"] = self.storage
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SandboxSpec:
        """Deserializes the SandboxSpec from a dictionary."""
        return cls(
            compute=_from_dict(d, "compute", ComputeSpec),
            environment=_from_dict(d, "environment", EnvironmentSpec),
            identity=_from_dict(d, "identity", IdentitySpec),
            network=_from_dict(d, "network", NetworkSpec),
            storage=_from_dict(d, "storage", StorageSpec),
        )


class SandboxState(Enum):
    """Lifecycle state of a Sandbox resource. STOPPING is the transient state while the sandbox is
    being stopped -- by a Stop request or inactivity auto-termination -- and settles to STOPPED once
    the operation completes."""

    SANDBOX_STATE_PENDING = "SANDBOX_STATE_PENDING"
    SANDBOX_STATE_RUNNING = "SANDBOX_STATE_RUNNING"
    SANDBOX_STATE_STOPPED = "SANDBOX_STATE_STOPPED"
    SANDBOX_STATE_STOPPING = "SANDBOX_STATE_STOPPING"


@dataclass
class SandboxStatus:
    state: Optional[SandboxState] = None
    """The current lifecycle state of the sandbox."""

    def as_dict(self) -> dict:
        """Serializes the SandboxStatus into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SandboxStatus into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SandboxStatus:
        """Deserializes the SandboxStatus from a dictionary."""
        return cls(state=_enum(d, "state", SandboxState))


@dataclass
class StorageSpec:
    """Storage configuration for the sandbox."""

    persistence_enabled: Optional[bool] = None
    """Whether the home directory persists when the sandbox stops. Set at creation. See `storage
    <https://docs.databricks.com/en/compute/serverless/sandbox#storage>`__."""

    def as_dict(self) -> dict:
        """Serializes the StorageSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.persistence_enabled is not None:
            body["persistence_enabled"] = self.persistence_enabled
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StorageSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.persistence_enabled is not None:
            body["persistence_enabled"] = self.persistence_enabled
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StorageSpec:
        """Deserializes the StorageSpec from a dictionary."""
        return cls(persistence_enabled=d.get("persistence_enabled", None))


class SandboxAPI:
    """Create, manage, and control the lifecycle of sandboxes -- isolated, pre-configured, low-latency Serverless
    compute environments for running code."""

    def __init__(self, api_client):
        self._api = api_client

    def create_directory(self, parent: str, path: str, *, parents: Optional[bool] = None) -> CreateDirectoryResponse:
        """Creates a directory, including missing parent directories by default.

        :param parent: str
          Sandbox resource name, for example ``sandboxes/my-sandbox``.
        :param path: str
          Absolute UTF-8 path of the directory.
        :param parents: bool (optional)
          Whether to create missing parent directories. Defaults to true. When true, succeeds if the directory
          already exists.

        :returns: :class:`CreateDirectoryResponse`
        """

        body = {}
        if parents is not None:
            body["parents"] = parents
        if path is not None:
            body["path"] = path
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/sandbox-files/{parent}/directories:make", body=body, headers=headers)
        return CreateDirectoryResponse.from_dict(res)

    def create_sandbox(self, sandbox: Sandbox, sandbox_id: str) -> Sandbox:
        """Creates a sandbox with the given ``sandbox_id`` and starts provisioning it asynchronously. The
        response includes the sandbox's current state in ``status.state``. If the state is
        ``SANDBOX_STATE_RUNNING``, you can run commands immediately. If the state is
        ``SANDBOX_STATE_PENDING``, you can poll GetSandbox to check when the sandbox is running. A sandbox
        that fails to provision ends in ``SANDBOX_STATE_STOPPED``. Returns ALREADY_EXISTS if a sandbox with
        the same ID already exists in the workspace.

        :param sandbox: :class:`Sandbox`
          The sandbox to create. An empty body creates a sandbox with the default configuration.
        :param sandbox_id: str
          Client-supplied ID that becomes the final path segment of the resource name. It must start with a
          lowercase letter, contain only lowercase letters, digits and hyphens, end with a letter or digit,
          and be at most 63 characters long. Values shaped like a UUID are rejected.

        :returns: :class:`Sandbox`
        """

        body = sandbox.as_dict()
        query = {}
        if sandbox_id is not None:
            query["sandbox_id"] = sandbox_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/sandboxes", query=query, body=body, headers=headers)
        return Sandbox.from_dict(res)

    def delete_path(self, parent: str, path: str, *, recursive: Optional[bool] = None) -> DeletePathResponse:
        """Deletes a file or directory. Set ``recursive`` to delete a non-empty directory. Succeeds if the file
        or directory does not exist.

        :param parent: str
          Sandbox resource name, for example ``sandboxes/my-sandbox``.
        :param path: str
          Absolute UTF-8 path of the entry to delete.
        :param recursive: bool (optional)
          Required for a non-empty directory.

        :returns: :class:`DeletePathResponse`
        """

        body = {}
        if path is not None:
            body["path"] = path
        if recursive is not None:
            body["recursive"] = recursive
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/sandbox-files/{parent}/paths:remove", body=body, headers=headers)
        return DeletePathResponse.from_dict(res)

    def delete_sandbox(self, name: str):
        """Deletes a sandbox, including the data in its home directory. A pending or running sandbox is stopped
        first and is removed once the teardown completes, after which GetSandbox returns NOT_FOUND. Deleting a
        sandbox that is already being deleted succeeds.

        :param name: str
          Resource name of the sandbox to delete, in the form ``sandboxes/{sandbox_id}``.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/{name}", headers=headers)

    def download_file(
        self,
        parent: str,
        path: str,
        *,
        byte_range: Optional[str] = None,
        if_match: Optional[str] = None,
        if_modified_since: Optional[str] = None,
        if_none_match: Optional[str] = None,
        if_range: Optional[str] = None,
        if_unmodified_since: Optional[str] = None,
    ) -> DownloadFileResponse:
        """Downloads a file as raw bytes. Supports byte ranges and conditional requests. Stopped sandboxes with
        persistence enabled start automatically. Symbolic links are followed.

        :param parent: str
          The sandbox resource name, in the form sandboxes/{sandbox_id}.
        :param path: str
          The absolute UTF-8 path of the file inside the sandbox.
        :param byte_range: str (optional)
          A single byte range, such as ``bytes=0-1023`` or ``bytes=-1024``. Equivalent to the Range header.
          Returns 206 for a partial download, 416 for an unsatisfiable range, or 400 for multiple ranges.
          Invalid ranges and ranges for empty files are ignored.
        :param if_match: str (optional)
          Entity tags or *. A mismatch returns 412 Precondition Failed. Equivalent to the If-Match header.
        :param if_modified_since: str (optional)
          An HTTP-date. Returns 304 if the file has not changed since this time. Ignored when If-None-Match is
          present. Equivalent to the If-Modified-Since header.
        :param if_none_match: str (optional)
          Entity tags or *. A match returns 304 Not Modified. Equivalent to the If-None-Match header.
        :param if_range: str (optional)
          A strong entity tag. A mismatch, weak entity tag, or HTTP-date causes a full download. Equivalent to
          the If-Range header.
        :param if_unmodified_since: str (optional)
          An HTTP-date. Returns 412 if the file has changed since this time. Ignored when If-Match is present.
          Equivalent to the If-Unmodified-Since header.

        :returns: :class:`DownloadFileResponse`
        """

        query = {}
        if byte_range is not None:
            query["byte_range"] = byte_range
        if if_match is not None:
            query["if_match"] = if_match
        if if_modified_since is not None:
            query["if_modified_since"] = if_modified_since
        if if_none_match is not None:
            query["if_none_match"] = if_none_match
        if if_range is not None:
            query["if_range"] = if_range
        if if_unmodified_since is not None:
            query["if_unmodified_since"] = if_unmodified_since
        if path is not None:
            query["path"] = path
        headers = {
            "Accept": "application/octet-stream",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        response_headers = [
            "Accept-Ranges",
            "Content-Length",
            "Content-Range",
            "Content-Type",
            "etag",
            "Last-Modified",
        ]
        res = self._api.do(
            "GET",
            f"/api/2.0/sandbox-files/{parent}/content",
            query=query,
            headers=headers,
            response_headers=response_headers,
            raw=True,
        )
        return DownloadFileResponse.from_dict(res)

    def execute_command_sync(
        self,
        name: str,
        cmd: str,
        *,
        args: Optional[List[str]] = None,
        envs: Optional[Dict[str, str]] = None,
        execution_timeout: Optional[Duration] = None,
    ) -> ExecuteCommandSyncResponse:
        """Runs a command in the sandbox and blocks until it exits, returning the captured stdout, stderr and
        exit code in a single response.

        Captures the first 512 KiB of stdout and stderr independently, measured as raw bytes before UTF-8
        conversion. Excess output is discarded and truncated is set without stopping the command.

        Requests are limited to 55 seconds. Use streaming command execution for longer-running commands.

        :param name: str
          Resource name of the sandbox to run the command in, in the form ``sandboxes/{sandbox_id}``. Bound
          from the URL path.
        :param cmd: str
          Program to execute (e.g. ``/bin/echo``).
        :param args: List[str] (optional)
          Arguments passed to ``cmd``.
        :param envs: Dict[str,str] (optional)
          Extra environment variables for the command's process, merged over the sandbox's default
          environment.
        :param execution_timeout: Duration (optional)
          Maximum execution duration. If omitted, the service default applies. The whole request, including
          sandbox startup, is limited to 55 seconds. Larger values are not rejected. They are lowered
          automatically to fit the time left in that limit. Expiration returns TIMED_OUT and terminates the
          command. The execution limit is separate from transport deadlines and cleanup. Zero, negative or
          invalid durations are rejected with INVALID_ARGUMENT.

        :returns: :class:`ExecuteCommandSyncResponse`
        """

        body = {}
        if args is not None:
            body["args"] = [v for v in args]
        if cmd is not None:
            body["cmd"] = cmd
        if envs is not None:
            body["envs"] = envs
        if execution_timeout is not None:
            body["execution_timeout"] = execution_timeout.ToJsonString()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/sandbox-exec/{name}/exec-sync", body=body, headers=headers)
        return ExecuteCommandSyncResponse.from_dict(res)

    def get_metadata(self, parent: str, path: str) -> GetMetadataResponse:
        """Gets file or directory metadata. For a symbolic link, returns the link's own metadata.

        :param parent: str
          Sandbox resource name, for example ``sandboxes/my-sandbox``.
        :param path: str
          Absolute UTF-8 path of the entry to inspect.

        :returns: :class:`GetMetadataResponse`
        """

        query = {}
        if path is not None:
            query["path"] = path
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/sandbox-files/{parent}/paths:describe", query=query, headers=headers)
        return GetMetadataResponse.from_dict(res)

    def get_sandbox(self, name: str) -> Sandbox:
        """Retrieves a Sandbox by name.

        :param name: str
          Resource name of the sandbox to retrieve, in the form ``sandboxes/{sandbox_id}``.

        :returns: :class:`Sandbox`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/{name}", headers=headers)
        return Sandbox.from_dict(res)

    def list_commands(
        self, parent: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> ListCommandsResponse:
        """Lists the tracked command executions (running and completed) in a sandbox, newest first.

        :param parent: str
          The sandbox whose commands to list, in the form ``sandboxes/{sandbox_id}``.
        :param page_size: int (optional)
          Maximum number of commands to return. The server may return fewer, even when more commands remain.
          If unspecified or 0, the server chooses a default. The server coerces larger values to its maximum.
          Must not be negative.
        :param page_token: str (optional)
          Page token returned by a previous ListCommands call. Use this to retrieve the next page of results.

        :returns: :class:`ListCommandsResponse`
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

        res = self._api.do("GET", f"/api/2.0/sandbox-exec/{parent}/commands", query=query, headers=headers)
        return ListCommandsResponse.from_dict(res)

    def list_directory_contents(
        self, parent: str, path: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[SandboxFileInfo]:
        """Lists a directory's immediate children in UTF-8 name order. Later pages may reflect concurrent
        changes.

        :param parent: str
          Sandbox resource name, for example ``sandboxes/my-sandbox``.
        :param path: str
          Absolute UTF-8 path of the directory.
        :param page_size: int (optional)
          Zero uses the default of 1000; values above 1000 are clamped to 1000.
        :param page_token: str (optional)
          The token from a prior response. Keep parent and path unchanged between pages.

        :returns: Iterator over :class:`SandboxFileInfo`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        if path is not None:
            query["path"] = path
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do(
                "GET", f"/api/2.0/sandbox-files/{parent}/directory-entries", query=query, headers=headers
            )
            if "contents" in json:
                for v in json["contents"]:
                    yield SandboxFileInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_sandboxes(self, *, page_size: Optional[int] = None, page_token: Optional[str] = None) -> Iterator[Sandbox]:
        """Lists the sandboxes in the workspace that are visible to the caller, including stopped sandboxes.
        Sandboxes that are being deleted are not returned.

        :param page_size: int (optional)
          Maximum number of sandboxes to return in one page. When unset or 0 the server returns up to 1000
          sandboxes; values above 5000 are reduced to 5000.
        :param page_token: str (optional)
          Page token from the ``next_page_token`` of a previous ListSandboxes response. Omit it to retrieve
          the first page.

        :returns: Iterator over :class:`Sandbox`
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
            json = self._api.do("GET", "/api/2.0/sandboxes", query=query, headers=headers)
            if "sandboxes" in json:
                for v in json["sandboxes"]:
                    yield Sandbox.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def rename_path(self, parent: str, source: str, destination: str) -> RenamePathResponse:
        """Renames a file or directory. The destination must not exist and must be on the same filesystem.

        :param parent: str
          Sandbox resource name, for example ``sandboxes/my-sandbox``.
        :param source: str
          Absolute UTF-8 path to move.
        :param destination: str
          Exact absolute UTF-8 destination; it must not already exist.

        :returns: :class:`RenamePathResponse`
        """

        body = {}
        if destination is not None:
            body["destination"] = destination
        if source is not None:
            body["source"] = source
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/sandbox-files/{parent}/paths:rename", body=body, headers=headers)
        return RenamePathResponse.from_dict(res)

    def start_sandbox(self, name: str) -> Sandbox:
        """Starts a stopped sandbox with persistence enabled, restoring its home directory. Call GetSandbox until
        the state is ``SANDBOX_STATE_RUNNING`` or, if startup fails, ``SANDBOX_STATE_STOPPED``.

        :param name: str
          Resource name of the sandbox to start, in the form ``sandboxes/{sandbox_id}``.

        :returns: :class:`Sandbox`
        """

        body = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/{name}/start", body=body, headers=headers)
        return Sandbox.from_dict(res)

    def stop_sandbox(self, name: str) -> Sandbox:
        """Stops a sandbox with persistence enabled, preserving its home directory for the next start. Other
        local changes are discarded. Call GetSandbox until the state is ``SANDBOX_STATE_STOPPED``. Succeeds if
        the sandbox is already stopped or stopping.

        :param name: str
          Resource name of the sandbox to stop, in the form ``sandboxes/{sandbox_id}``.

        :returns: :class:`Sandbox`
        """

        body = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/{name}/stop", body=body, headers=headers)
        return Sandbox.from_dict(res)

    def update_sandbox(self, name: str, sandbox: Sandbox, update_mask: FieldMask) -> Sandbox:
        """Updates mutable fields on an existing Sandbox. Allowlisted update_mask paths today: display_name,
        spec.compute.inactivity_timeout. Returns INVALID_PARAMETER_VALUE for empty masks or unknown paths;
        NOT_FOUND if the sandbox does not exist.

        :param name: str
          Resource name of the sandbox to update, in the form ``sandboxes/{sandbox_id}``.
        :param sandbox: :class:`Sandbox`
          The Sandbox resource carrying new field values. Only fields named in ``update_mask`` are read;
          unmasked fields are ignored.
        :param update_mask: FieldMask
          Field paths to update. Must be a non-empty subset of:

          - display_name
          - spec.compute.inactivity_timeout Any other path returns INVALID_PARAMETER_VALUE.

        :returns: :class:`Sandbox`
        """

        body = sandbox.as_dict()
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

        res = self._api.do("PATCH", f"/api/2.0/{name}", query=query, body=body, headers=headers)
        return Sandbox.from_dict(res)

    def upload_file(self, parent: str, contents: BinaryIO, path: str, *, overwrite: Optional[bool] = None):
        """Uploads raw bytes to a file, creating missing parent directories and replacing existing contents by
        default. Stopped sandboxes with persistence enabled start automatically. Returns 201 Created for a new
        file or 204 No Content for a replacement.

        :param parent: str
          The sandbox resource name, in the form sandboxes/{sandbox_id}.
        :param contents: BinaryIO
          The file contents as raw bytes. An empty body creates an empty file.
        :param path: str
          The absolute UTF-8 destination path inside the sandbox.
        :param overwrite: bool (optional)
          Whether to replace an existing file. Defaults to true. When false, an existing destination returns
          412 Precondition Failed. Equivalent to ``If-None-Match: *``; conflicting options return 400.


        """

        query = {}
        if overwrite is not None:
            query["overwrite"] = overwrite
        if path is not None:
            query["path"] = path
        headers = {
            "Content-Type": "application/octet-stream",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("PUT", f"/api/2.0/sandbox-files/{parent}/content", query=query, headers=headers, data=contents)
