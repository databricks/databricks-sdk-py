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
import uuid

from databricks.sdk.service._internal import (
    _enum,
    _repeated_dict,
    _timestamp,
)
from databricks.sdk.common.types.fieldmask import FieldMask


_LOG = logging.getLogger("databricks.sdk")


# all definitions in this file are in alphabetical order


@dataclass
class AssetLink:
    """A reference or provenance link from a page to an asset. Links are immutable; to change the
    target, delete and re-create the link."""

    asset_type: AssetType
    """Kind of asset this link points to. Required on create; ``ASSET_TYPE_UNSPECIFIED`` is not a valid
    target type."""

    asset_scope_id: str
    """Containing scope of the asset. Required on create for every asset type:
    
    - UC table: metastore UUID.
    - Workspace asset: decimal workspace ID string.
    - Account page or external URL: the calling account UUID. Pass the bare ID, without a
      resource-name prefix. Query and Genie links, dashboard UUID inputs, and app-name inputs
      require this scope to match the caller's workspace."""

    asset_id: str
    """Target identifier within ``asset_scope_id``. Required on create. The accepted format depends on
    ``asset_type``; see the identifier rules on each AssetType. For Databricks assets, pass the bare
    identifier rather than a resource name such as ``pages/{page_id}`` or ``queries/{query_id}``.
    External assets use the full URL. Create and Get return table FQNs, app UUIDs, query UUIDs, and
    native Genie space IDs."""

    create_time: Optional[Timestamp] = None
    """Server-assigned creation time, formatted as an RFC 3339 timestamp in JSON."""

    name: Optional[str] = None
    """Resource name of the link. Server-assigned on create, immutable thereafter. Format:
    ``pages/{page_id}/asset-link-categories/{category}/asset-links/{link_id}``, where ``category``
    is ``SOURCE`` or ``RELATED_ASSETS`` and ``link_id`` is a server-generated UUID. Omit on create;
    use the returned name for Get/Delete."""

    def as_dict(self) -> dict:
        """Serializes the AssetLink into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.asset_id is not None:
            body["asset_id"] = self.asset_id
        if self.asset_scope_id is not None:
            body["asset_scope_id"] = self.asset_scope_id
        if self.asset_type is not None:
            body["asset_type"] = self.asset_type.value
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AssetLink into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.asset_id is not None:
            body["asset_id"] = self.asset_id
        if self.asset_scope_id is not None:
            body["asset_scope_id"] = self.asset_scope_id
        if self.asset_type is not None:
            body["asset_type"] = self.asset_type
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AssetLink:
        """Deserializes the AssetLink from a dictionary."""
        return cls(
            asset_id=d.get("asset_id", None),
            asset_scope_id=d.get("asset_scope_id", None),
            asset_type=_enum(d, "asset_type", AssetType),
            create_time=_timestamp(d, "create_time"),
            name=d.get("name", None),
        )


class AssetType(Enum):
    """Kind of asset an AssetLink points to."""

    ASSET_TYPE_ACCOUNT_PAGE = "ASSET_TYPE_ACCOUNT_PAGE"
    ASSET_TYPE_ACCOUNT_USER = "ASSET_TYPE_ACCOUNT_USER"
    ASSET_TYPE_EXTERNAL_URL = "ASSET_TYPE_EXTERNAL_URL"
    ASSET_TYPE_UC_TABLE = "ASSET_TYPE_UC_TABLE"
    ASSET_TYPE_WORKSPACE_APP = "ASSET_TYPE_WORKSPACE_APP"
    ASSET_TYPE_WORKSPACE_DASHBOARD = "ASSET_TYPE_WORKSPACE_DASHBOARD"
    ASSET_TYPE_WORKSPACE_DBSQL_QUERY = "ASSET_TYPE_WORKSPACE_DBSQL_QUERY"
    ASSET_TYPE_WORKSPACE_GENIE_AGENT = "ASSET_TYPE_WORKSPACE_GENIE_AGENT"
    ASSET_TYPE_WORKSPACE_NOTEBOOK = "ASSET_TYPE_WORKSPACE_NOTEBOOK"


@dataclass
class ListPagesResponse:
    """Response for ListPages."""

    next_page_token: Optional[str] = None
    """Opaque continuation token. Pass as ``page_token`` to continue, even if this response contains
    fewer than ``page_size`` pages or no pages. An absent or empty token means there are no more
    results."""

    pages: Optional[List[Page]] = None
    """The requested pages. Each page includes only ``name``, ``display_name``, ``domain``, ``state``,
    and ``update_time``. Use GetPage for the full resource. The list can be empty even when
    ``next_page_token`` is present."""

    def as_dict(self) -> dict:
        """Serializes the ListPagesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.pages:
            body["pages"] = [v.as_dict() for v in self.pages]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListPagesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.pages:
            body["pages"] = self.pages
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListPagesResponse:
        """Deserializes the ListPagesResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), pages=_repeated_dict(d, "pages", Page))


@dataclass
class Page:
    """A knowledge page: a domain-scoped governance document describing a concept or term in the
    account."""

    body: Optional[str] = None
    """Page body as Markdown text. An update replaces the entire body when ``body`` is selected by
    ``update_mask``."""

    create_time: Optional[Timestamp] = None
    """Server-assigned creation time, formatted as an RFC 3339 timestamp in JSON."""

    description: Optional[str] = None
    """Short description of the page. An update replaces the description when ``description`` is
    selected by ``update_mask``."""

    display_name: Optional[str] = None
    """Human-readable title, 1 to 200 characters. Required on create and when selected by
    ``update_mask``. Published titles must be unique within the domain."""

    domain: Optional[str] = None
    """Resource name of the domain this page belongs to; format ``domains/{domain_id}``. Required on
    create and when selected by ``update_mask``. Use the full resource name rather than a bare
    domain ID."""

    name: Optional[str] = None
    """Resource name in the form ``pages/{page_id}``, where ``page_id`` is a server-generated UUID.
    Omit on create; required to identify the page on update. Get and Delete also address pages by
    this full resource name."""

    owner_ids: Optional[List[str]] = None
    """Decimal principal ID strings for the page's single owner: a user, group, or service principal.
    Use principal IDs rather than email addresses or service-principal application UUIDs. On create,
    an omitted or empty list defaults to the caller; at most one ID may be supplied. An update
    selecting ``owner_ids`` in ``update_mask`` must supply exactly one ID to replace the owner."""

    state: Optional[State] = None
    """Lifecycle state. Omitting it on create defaults to ``DRAFT``. Set ``PUBLISHED`` to publish or
    ``DRAFT`` to unpublish. An update selecting ``state`` in ``update_mask`` must explicitly supply
    ``DRAFT`` or ``PUBLISHED``."""

    synonyms: Optional[List[str]] = None
    """Alternate names or abbreviations. Accepts at most 50 entries, each 1 to 200 characters. Values
    are trimmed, deduplicated, and sorted. An update replaces the entire list when ``synonyms`` is
    selected by ``update_mask``; an empty list clears it."""

    update_time: Optional[Timestamp] = None
    """Server-assigned last-update time, formatted as an RFC 3339 timestamp in JSON."""

    def as_dict(self) -> dict:
        """Serializes the Page into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.body is not None:
            body["body"] = self.body
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.description is not None:
            body["description"] = self.description
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.domain is not None:
            body["domain"] = self.domain
        if self.name is not None:
            body["name"] = self.name
        if self.owner_ids:
            body["owner_ids"] = [v for v in self.owner_ids]
        if self.state is not None:
            body["state"] = self.state.value
        if self.synonyms:
            body["synonyms"] = [v for v in self.synonyms]
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Page into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.body is not None:
            body["body"] = self.body
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.description is not None:
            body["description"] = self.description
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.domain is not None:
            body["domain"] = self.domain
        if self.name is not None:
            body["name"] = self.name
        if self.owner_ids:
            body["owner_ids"] = self.owner_ids
        if self.state is not None:
            body["state"] = self.state
        if self.synonyms:
            body["synonyms"] = self.synonyms
        if self.update_time is not None:
            body["update_time"] = self.update_time
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Page:
        """Deserializes the Page from a dictionary."""
        return cls(
            body=d.get("body", None),
            create_time=_timestamp(d, "create_time"),
            description=d.get("description", None),
            display_name=d.get("display_name", None),
            domain=d.get("domain", None),
            name=d.get("name", None),
            owner_ids=d.get("owner_ids", None),
            state=_enum(d, "state", State),
            synonyms=d.get("synonyms", None),
            update_time=_timestamp(d, "update_time"),
        )


class State(Enum):
    """Lifecycle state of a Page."""

    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"


class KnowledgeAPI:
    """Create and manage knowledge pages — business terms and concepts organized by domain and linked to
    tables, dashboards, notebooks, and other assets so users can discover trusted, governed definitions."""

    def __init__(self, api_client):
        self._api = api_client

    def create_asset_link(self, parent: str, asset_link: AssetLink) -> AssetLink:
        """Create an asset link on a page. For REST, send AssetLink fields directly as the JSON request body; the
        parent path supplies the page and category. An existing target with the same asset type, scope, and
        resolved asset ID in that page/category returns the original link and creation time.

        :param parent: str
          Category collection on the page in which to create the link. Format:
          ``pages/{page_id}/asset-link-categories/{category}``, where ``{category}`` is a ``LinkCategory``
          value (``SOURCE`` or ``RELATED_ASSETS``).
        :param asset_link: :class:`AssetLink`
          The link to create. ``asset_type``, ``asset_scope_id``, and ``asset_id`` are required. The server
          assigns ``name`` and ``create_time``; the path supplies the page and category. A duplicate target in
          that category returns the existing link.

        :returns: :class:`AssetLink`
        """

        body = asset_link.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/knowledge/{parent}/asset-links", body=body, headers=headers)
        return AssetLink.from_dict(res)

    def create_page(self, page: Page, *, request_id: Optional[str] = None) -> Page:
        """Create a knowledge page. Optional ``request_id`` makes retries idempotent while the page exists;
        without it, retries can create duplicate drafts. For REST, send Page fields as the JSON body and
        ``request_id`` as a query parameter. When page permissions are enforced, creating a published page or
        assigning another owner requires Page Manager or Domain Admin permissions on the domain, including
        inherited grants. Creating your own draft requires neither grant.

        Errors: ``INVALID_PARAMETER_VALUE`` (missing ``page``/``domain`` or field validation), ``NOT_FOUND``
        (the referenced ``domain`` does not exist), ``ALREADY_EXISTS`` (a published page with the same
        ``domain`` and ``display_name`` already exists), ``PERMISSION_DENIED`` (insufficient permissions),
        ``RESOURCE_EXHAUSTED`` (rate limited), ``INTERNAL_ERROR`` (unexpected failure).

        :param page: :class:`Page`
          The page to create. ``domain`` and ``display_name`` are required; the server assigns ``name``,
          ``create_time``, and ``update_time``. Other fields follow the defaults and format requirements
          documented on Page.
        :param request_id: str (optional)
          Optional UUIDv4 scoped to the account and caller. Retries return the current page without applying
          retry payload changes. Every retry must pass request validation and current create permissions, plus
          view permission on the returned page. Deletion releases the token; later retries may create a new
          page.

        :returns: :class:`Page`
        """

        if request_id is None or request_id == "":
            request_id = str(uuid.uuid4())
        body = page.as_dict()
        query = {}
        if request_id is not None:
            query["request_id"] = request_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/knowledge/pages", query=query, body=body, headers=headers)
        return Page.from_dict(res)

    def delete_asset_link(self, name: str):
        """Delete an asset link by its full resource name. Returns NOT_FOUND if the link does not exist,
        including when it has already been deleted.

        :param name: str
          Resource name of the link to delete. Format:
          ``pages/{page_id}/asset-link-categories/{category}/asset-links/{link_id}``


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/knowledge/{name}", headers=headers)

    def delete_page(self, name: str):
        """Delete a knowledge page by resource name.

        Returns ``NOT_FOUND`` if no page with the given ``name`` exists.

        :param name: str
          Resource name of the page to delete. Format: ``pages/{page_id}``


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/knowledge/{name}", headers=headers)

    def get_asset_link(self, name: str) -> AssetLink:
        """Get an asset link by its full resource name. Table links return the table's current FQN and require
        access to that table. Query and Genie links return native UUIDs and require access in the caller's
        workspace. Returns NOT_FOUND if the link is missing or its target identifier cannot be resolved.

        :param name: str
          Resource name of the link to retrieve. Format:
          ``pages/{page_id}/asset-link-categories/{category}/asset-links/{link_id}``

        :returns: :class:`AssetLink`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/knowledge/{name}", headers=headers)
        return AssetLink.from_dict(res)

    def get_page(self, name: str) -> Page:
        """Get a knowledge page by resource name.

        Returns ``NOT_FOUND`` if no page with the given ``name`` exists.

        :param name: str
          Resource name of the page to retrieve. Format: ``pages/{page_id}``

        :returns: :class:`Page`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/knowledge/{name}", headers=headers)
        return Page.from_dict(res)

    def list_pages(
        self, *, filter: Optional[str] = None, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[Page]:
        """List visible knowledge pages in the account, optionally narrowed by ``domain`` and ``state``. With a
        domain filter, the caller must administer that domain, including through inherited grants. Without a
        domain filter, including when filtering only by state, account-wide Manage Discover or Account Admin
        permission is required. List returns page metadata.

        :param filter: str (optional)
          Filter clauses with double-quoted values, joined by uppercase ``AND``. Each field may appear once:

          - ``domain = "domains/{domain_id}"`` includes that domain and its subdomains.
          - ``state = "DRAFT"`` or ``state = "PUBLISHED"`` matches that state exactly. For example: ``domain =
            "domains/{domain_id}" AND state = "PUBLISHED"``. Other fields and operators are not supported. An
            omitted or blank filter lists visible pages across the account, subject to ListPages permissions.
        :param page_size: int (optional)
          Maximum number of pages to return, from 1 to 100. Defaults to 50 when omitted. The server may return
          fewer.
        :param page_token: str (optional)
          Opaque ``next_page_token`` from a previous ListPages response. Omit on the first request; pass it
          unchanged and keep the same filter when continuing.

        :returns: Iterator over :class:`Page`
        """

        query = {}
        if filter is not None:
            query["filter"] = filter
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
            json = self._api.do("GET", "/api/2.0/knowledge/pages", query=query, headers=headers)
            if "pages" in json:
                for v in json["pages"]:
                    yield Page.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update_page(self, name: str, page: Page, update_mask: FieldMask) -> Page:
        """Update an existing knowledge page. For REST, send Page fields directly as the JSON body and supply
        ``update_mask`` as a query parameter. The resource ``name`` identifies the page; omitted mask fields
        retain their stored values.

        Errors: ``INVALID_PARAMETER_VALUE`` (field validation or a nonexistent target domain), ``NOT_FOUND``
        (the page does not exist), ``ALREADY_EXISTS`` (a rename or domain change would collide with another
        published page), ``PERMISSION_DENIED`` (insufficient permissions), ``RESOURCE_EXHAUSTED``,
        ``ABORTED``, ``INTERNAL_ERROR``.

        :param name: str
          Resource name in the form ``pages/{page_id}``, where ``page_id`` is a server-generated UUID. Omit on
          create; required to identify the page on update. Get and Delete also address pages by this full
          resource name.
        :param page: :class:`Page`
          The page to update. ``name`` is required in the form ``pages/{page_id}``. Only fields selected by
          ``update_mask`` are written.
        :param update_mask: FieldMask
          Nonempty set of Page fields to update. Supported paths are ``domain``, ``display_name``, ``body``,
          ``synonyms``, ``description``, ``state``, and ``owner_ids``, without a ``page.`` prefix. Wildcards
          and server-assigned fields are not supported. In REST requests, pass a comma-separated query
          parameter, for example ``update_mask=display_name,body``. There is no implicit update of all fields.

        :returns: :class:`Page`
        """

        body = page.as_dict()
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

        res = self._api.do("PATCH", f"/api/2.0/knowledge/{name}", query=query, body=body, headers=headers)
        return Page.from_dict(res)
