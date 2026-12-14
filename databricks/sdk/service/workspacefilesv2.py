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
    _int64,
    _repeated_dict,
    _timestamp,
)


_LOG = logging.getLogger("databricks.sdk")


# all definitions in this file are in alphabetical order


@dataclass
class ListObjectsResponse:
    """One page of the objects in a workspace directory, and a token for the next page."""

    next_page_token: Optional[str] = None
    """Token for the next page. Empty when there are no more objects."""

    objects: Optional[List[ObjectInfo]] = None
    """Objects in the directory that the caller can read. The order is not guaranteed."""

    def as_dict(self) -> dict:
        """Serializes the ListObjectsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.objects:
            body["objects"] = [v.as_dict() for v in self.objects]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListObjectsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.objects:
            body["objects"] = self.objects
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListObjectsResponse:
        """Deserializes the ListObjectsResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), objects=_repeated_dict(d, "objects", ObjectInfo))


@dataclass
class ObjectInfo:
    """An object in a workspace directory, as returned by ListObjects."""

    path: str
    """Absolute path of the object, for example ``/Users/user@example.com/project/notebook``. Starts
    with ``/Workspace`` when ``parent`` does."""

    create_time: Optional[Timestamp] = None
    """Time the object was created."""

    directory_info: Optional[ObjectInfoDirectoryInfo] = None
    """Additional metadata about the directory. Only set for objects of type ``DIRECTORY``."""

    object_id: Optional[int] = None
    """Unique identifier of the object."""

    object_type: Optional[ObjectType] = None
    """The type of the object."""

    update_time: Optional[Timestamp] = None
    """Time the object was last changed, including a content change, rename, or move."""

    def as_dict(self) -> dict:
        """Serializes the ObjectInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.directory_info:
            body["directory_info"] = self.directory_info.as_dict()
        if self.object_id is not None:
            body["object_id"] = self.object_id
        if self.object_type is not None:
            body["object_type"] = self.object_type.value
        if self.path is not None:
            body["path"] = self.path
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ObjectInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.directory_info:
            body["directory_info"] = self.directory_info
        if self.object_id is not None:
            body["object_id"] = self.object_id
        if self.object_type is not None:
            body["object_type"] = self.object_type
        if self.path is not None:
            body["path"] = self.path
        if self.update_time is not None:
            body["update_time"] = self.update_time
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ObjectInfo:
        """Deserializes the ObjectInfo from a dictionary."""
        return cls(
            create_time=_timestamp(d, "create_time"),
            directory_info=_from_dict(d, "directory_info", ObjectInfoDirectoryInfo),
            object_id=_int64(d, "object_id"),
            object_type=_enum(d, "object_type", ObjectType),
            path=d.get("path", None),
            update_time=_timestamp(d, "update_time"),
        )


@dataclass
class ObjectInfoDirectoryInfo:
    """Additional metadata about a directory."""

    is_git_folder: Optional[bool] = None
    """Whether the directory is a Git folder, whose contents are version-controlled by a remote Git
    repository."""

    def as_dict(self) -> dict:
        """Serializes the ObjectInfoDirectoryInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.is_git_folder is not None:
            body["is_git_folder"] = self.is_git_folder
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ObjectInfoDirectoryInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.is_git_folder is not None:
            body["is_git_folder"] = self.is_git_folder
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ObjectInfoDirectoryInfo:
        """Deserializes the ObjectInfoDirectoryInfo from a dictionary."""
        return cls(is_git_folder=d.get("is_git_folder", None))


class ObjectType(Enum):
    """The type of a workspace object."""

    ALERT = "ALERT"
    BUNDLE_DEPLOYMENT = "BUNDLE_DEPLOYMENT"
    CDP_PROFILE_AGENTS = "CDP_PROFILE_AGENTS"
    COMMUNITY_CONNECTOR = "COMMUNITY_CONNECTOR"
    DASHBOARD = "DASHBOARD"
    DESIGNER_FILE = "DESIGNER_FILE"
    DIRECTORY = "DIRECTORY"
    FILE = "FILE"
    LIBRARY = "LIBRARY"
    MLFLOW_EXPERIMENT = "MLFLOW_EXPERIMENT"
    NOTEBOOK = "NOTEBOOK"
    SYMLINK = "SYMLINK"
    TYPE_UNSPECIFIED = "TYPE_UNSPECIFIED"


class WorkspaceFilesV2API:
    """Lists the objects in a workspace directory, one page at a time."""

    def __init__(self, api_client):
        self._api = api_client

    def list_objects(
        self, parent: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[ObjectInfo]:
        """Lists the objects in a directory, one page at a time. Objects of all types are returned, including
        dashboards, Genie spaces, and other assets stored in the workspace.

        :param parent: str
          Absolute path of the directory to list, for example ``/Users/user@example.com/project``. A file or
          notebook returns ``INVALID_PARAMETER_VALUE``.
        :param page_size: int (optional)
          Maximum number of objects to return. If unset or 0, defaults to 100. Values above 1000 are lowered
          to 1000, and negative values return ``INVALID_PARAMETER_VALUE``. The service may return fewer
          objects than this value, even when more pages remain.
        :param page_token: str (optional)
          Page token from a previous ListObjects call. Provide this to retrieve the next page. ``parent`` must
          match the call that returned the token.

        :returns: Iterator over :class:`ObjectInfo`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        if parent is not None:
            query["parent"] = parent
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/3.0/workspace/list", query=query, headers=headers)
            if "objects" in json:
                for v in json["objects"]:
                    yield ObjectInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]
