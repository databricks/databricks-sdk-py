# Code generated from OpenAPI specs by Databricks SDK Generator. DO NOT EDIT.
# ruff: noqa: F811, F841
# F401 is intentionally NOT covered: `make fmt` uses `ruff check --fix-only`
# to strip the fat-import header below; ignoring F401 would defeat that.

from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Any, Iterator, Optional

from google.protobuf.duration_pb2 import Duration
from google.protobuf.timestamp_pb2 import Timestamp

import logging

from databricks.sdk.service._internal import (
    _enum,
    _from_dict,
    _int64,
    _repeated_dict,
    _repeated_enum,
    _timestamp,
)
from databricks.sdk.common.types.fieldmask import FieldMask


_LOG = logging.getLogger("databricks.sdk")


# all definitions in this file are in alphabetical order


@dataclass
class ColumnInfo:
    """Column information (name and data type) for an index column. Surfaced on ``Index.column_info``."""

    name: Optional[str] = None
    """Name of the column."""

    type_text: Optional[str] = None
    """Data type of the column (e.g., "string", "int", "array<float>")."""

    def as_dict(self) -> dict:
        """Serializes the ColumnInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        if self.type_text is not None:
            body["type_text"] = self.type_text
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ColumnInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        if self.type_text is not None:
            body["type_text"] = self.type_text
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ColumnInfo:
        """Deserializes the ColumnInfo from a dictionary."""
        return cls(name=d.get("name", None), type_text=d.get("type_text", None))


@dataclass
class CustomTag:
    """User-defined key/value tag attached to an AI Search endpoint for cost attribution and access
    control."""

    key: str
    """Key field for an AI Search endpoint tag."""

    value: Optional[str] = None
    """[Optional] Value field for an AI Search endpoint tag."""

    def as_dict(self) -> dict:
        """Serializes the CustomTag into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CustomTag into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CustomTag:
        """Deserializes the CustomTag from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


@dataclass
class DataModificationResult:
    """Per-row outcome of a data-plane upsert or delete operation."""

    failed_primary_keys: Optional[List[str]] = None
    """Primary keys of rows that failed to process."""

    success_row_count: Optional[int] = None
    """Count of rows processed successfully."""

    def as_dict(self) -> dict:
        """Serializes the DataModificationResult into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.failed_primary_keys:
            body["failed_primary_keys"] = [v for v in self.failed_primary_keys]
        if self.success_row_count is not None:
            body["success_row_count"] = self.success_row_count
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DataModificationResult into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.failed_primary_keys:
            body["failed_primary_keys"] = self.failed_primary_keys
        if self.success_row_count is not None:
            body["success_row_count"] = self.success_row_count
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DataModificationResult:
        """Deserializes the DataModificationResult from a dictionary."""
        return cls(
            failed_primary_keys=d.get("failed_primary_keys", None), success_row_count=_int64(d, "success_row_count")
        )


class DataModificationStatus(Enum):
    """Overall outcome of a data-plane upsert or delete. Mirrors the legacy
    ``databricks.brickindexscheduler.UpsertDeleteDataStatus`` value-for-value."""

    FAILURE = "FAILURE"
    PARTIAL_SUCCESS = "PARTIAL_SUCCESS"
    SUCCESS = "SUCCESS"


@dataclass
class DeltaSyncIndexSpec:
    """Specification for a Delta Sync index — the index is kept in sync with a source Delta table."""

    pipeline_type: PipelineType
    """Sync mode of the pipeline that keeps the index up to date. ``TRIGGERED`` syncs at creation and
    then each time SyncIndex is called; ``CONTINUOUS`` processes source changes as they arrive.
    Storage Optimized endpoints accept only ``TRIGGERED``, and an unset value is rejected."""

    columns_to_sync: Optional[List[str]] = None
    """Columns of the source table to include in the index. When empty, all columns are synced. The
    primary key and the embedding source or vector column are always synced. Only synced columns can
    be returned in query results or used in filters."""

    embedding_source_columns: Optional[List[EmbeddingSourceColumn]] = None
    """Columns whose text Databricks embeds during sync, using the model endpoint named on each column.
    Set either this field or ``embedding_vector_columns``, not both."""

    embedding_vector_columns: Optional[List[EmbeddingVectorColumn]] = None
    """Columns of the source table that already hold precomputed embedding vectors. Set either this
    field or ``embedding_source_columns``, not both."""

    embedding_writeback_table: Optional[str] = None
    """Three-level name of a Delta table to write the synced rows and computed embeddings to. It
    applies only when embeddings are computed from ``embedding_source_columns``, and the table must
    not already exist."""

    pipeline_id: Optional[str] = None
    """The ID of the pipeline that is used to sync the index."""

    source_table: Optional[str] = None
    """Three-level Unity Catalog name of the source Delta table, in the form ``catalog.schema.table``."""

    def as_dict(self) -> dict:
        """Serializes the DeltaSyncIndexSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.columns_to_sync:
            body["columns_to_sync"] = [v for v in self.columns_to_sync]
        if self.embedding_source_columns:
            body["embedding_source_columns"] = [v.as_dict() for v in self.embedding_source_columns]
        if self.embedding_vector_columns:
            body["embedding_vector_columns"] = [v.as_dict() for v in self.embedding_vector_columns]
        if self.embedding_writeback_table is not None:
            body["embedding_writeback_table"] = self.embedding_writeback_table
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.pipeline_type is not None:
            body["pipeline_type"] = self.pipeline_type.value
        if self.source_table is not None:
            body["source_table"] = self.source_table
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeltaSyncIndexSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.columns_to_sync:
            body["columns_to_sync"] = self.columns_to_sync
        if self.embedding_source_columns:
            body["embedding_source_columns"] = self.embedding_source_columns
        if self.embedding_vector_columns:
            body["embedding_vector_columns"] = self.embedding_vector_columns
        if self.embedding_writeback_table is not None:
            body["embedding_writeback_table"] = self.embedding_writeback_table
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.pipeline_type is not None:
            body["pipeline_type"] = self.pipeline_type
        if self.source_table is not None:
            body["source_table"] = self.source_table
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeltaSyncIndexSpec:
        """Deserializes the DeltaSyncIndexSpec from a dictionary."""
        return cls(
            columns_to_sync=d.get("columns_to_sync", None),
            embedding_source_columns=_repeated_dict(d, "embedding_source_columns", EmbeddingSourceColumn),
            embedding_vector_columns=_repeated_dict(d, "embedding_vector_columns", EmbeddingVectorColumn),
            embedding_writeback_table=d.get("embedding_writeback_table", None),
            pipeline_id=d.get("pipeline_id", None),
            pipeline_type=_enum(d, "pipeline_type", PipelineType),
            source_table=d.get("source_table", None),
        )


@dataclass
class DirectAccessIndexSpec:
    """Specification for a Direct Access index — the customer manages vectors and metadata directly."""

    embedding_source_columns: Optional[List[EmbeddingSourceColumn]] = None
    """Columns that contain the text to embed, each with the model endpoint that computes its
    embeddings."""

    embedding_vector_columns: Optional[List[EmbeddingVectorColumn]] = None
    """Columns that hold precomputed embedding vectors. A single vector column is supported, and it
    cannot be the primary key."""

    schema_json: Optional[str] = None
    """The schema of the index in JSON format, mapping each column name to its type. Supported types
    are ``integer``, ``long``, ``float``, ``double``, ``boolean``, ``string``, ``date``,
    ``timestamp``. Supported types for vector columns: ``array<float>``, ``array<double>``. The
    schema must include the primary key column and the embedding vector column."""

    def as_dict(self) -> dict:
        """Serializes the DirectAccessIndexSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.embedding_source_columns:
            body["embedding_source_columns"] = [v.as_dict() for v in self.embedding_source_columns]
        if self.embedding_vector_columns:
            body["embedding_vector_columns"] = [v.as_dict() for v in self.embedding_vector_columns]
        if self.schema_json is not None:
            body["schema_json"] = self.schema_json
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DirectAccessIndexSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.embedding_source_columns:
            body["embedding_source_columns"] = self.embedding_source_columns
        if self.embedding_vector_columns:
            body["embedding_vector_columns"] = self.embedding_vector_columns
        if self.schema_json is not None:
            body["schema_json"] = self.schema_json
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DirectAccessIndexSpec:
        """Deserializes the DirectAccessIndexSpec from a dictionary."""
        return cls(
            embedding_source_columns=_repeated_dict(d, "embedding_source_columns", EmbeddingSourceColumn),
            embedding_vector_columns=_repeated_dict(d, "embedding_vector_columns", EmbeddingVectorColumn),
            schema_json=d.get("schema_json", None),
        )


@dataclass
class EmbeddingSourceColumn:
    """Name of an embedding source column and its associated embedding model endpoint."""

    embedding_model_endpoint: Optional[str] = None
    """Name of the embedding model endpoint, used by default for both ingestion and querying."""

    model_endpoint_name_for_query: Optional[str] = None
    """Name of the embedding model endpoint which, if specified, is used for querying (not ingestion)."""

    name: Optional[str] = None
    """Name of the column whose text is embedded."""

    def as_dict(self) -> dict:
        """Serializes the EmbeddingSourceColumn into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.embedding_model_endpoint is not None:
            body["embedding_model_endpoint"] = self.embedding_model_endpoint
        if self.model_endpoint_name_for_query is not None:
            body["model_endpoint_name_for_query"] = self.model_endpoint_name_for_query
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EmbeddingSourceColumn into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.embedding_model_endpoint is not None:
            body["embedding_model_endpoint"] = self.embedding_model_endpoint
        if self.model_endpoint_name_for_query is not None:
            body["model_endpoint_name_for_query"] = self.model_endpoint_name_for_query
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EmbeddingSourceColumn:
        """Deserializes the EmbeddingSourceColumn from a dictionary."""
        return cls(
            embedding_model_endpoint=d.get("embedding_model_endpoint", None),
            model_endpoint_name_for_query=d.get("model_endpoint_name_for_query", None),
            name=d.get("name", None),
        )


@dataclass
class EmbeddingVectorColumn:
    """Name and dimension of an embedding vector column."""

    embedding_dimension: Optional[int] = None
    """Number of elements in each embedding vector. It must be positive."""

    name: Optional[str] = None
    """Name of the column that holds the precomputed embedding vectors."""

    def as_dict(self) -> dict:
        """Serializes the EmbeddingVectorColumn into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.embedding_dimension is not None:
            body["embedding_dimension"] = self.embedding_dimension
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EmbeddingVectorColumn into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.embedding_dimension is not None:
            body["embedding_dimension"] = self.embedding_dimension
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EmbeddingVectorColumn:
        """Deserializes the EmbeddingVectorColumn from a dictionary."""
        return cls(embedding_dimension=d.get("embedding_dimension", None), name=d.get("name", None))


@dataclass
class Endpoint:
    """An AI Search endpoint — compute infrastructure that hosts AI Search indexes and serves queries
    against them. Customers create, query, and delete endpoints; the system manages provisioning,
    scaling, and health status."""

    endpoint_type: EndpointType
    """Type of endpoint. Required on create and immutable thereafter."""

    budget_policy_id: Optional[str] = None
    """ID of the serverless budget policy to apply to the endpoint. The caller must have permission to
    use the policy. Set either this field or ``usage_policy_id``, not both. Responses do not echo
    this field; they report the applied policy in ``effective_budget_policy_id``."""

    create_time: Optional[Timestamp] = None
    """Time the endpoint was created."""

    creator: Optional[str] = None
    """User name of the principal that created the endpoint. For a user, it is the user's email
    address; for any other principal, it is the principal's unique name."""

    custom_tags: Optional[List[CustomTag]] = None
    """Custom tags assigned to the endpoint. On update, the list replaces all of the endpoint's
    existing tags."""

    effective_budget_policy_id: Optional[str] = None
    """ID of the budget policy that is currently applied to the endpoint."""

    endpoint_status: Optional[EndpointStatus] = None
    """Current lifecycle state of the endpoint, with an optional message that explains it."""

    guidance: Optional[EndpointGuidance] = None
    """Guidance for this endpoint: the guidance types that can apply to it, when Target QPS was last
    changed and, when the ``GetEndpoint`` request sets ``include_target_qps_recommendation``, Target
    QPS recommendations. Returned by ``GetEndpoint`` and ``UpdateEndpoint`` when endpoint guidance
    is available in the workspace; unset otherwise."""

    id: Optional[str] = None
    """System-generated UUID that uniquely identifies the endpoint."""

    index_count: Optional[int] = None
    """Number of indexes on the endpoint"""

    last_updated_user: Optional[str] = None
    """User name of the principal that last updated the endpoint, in the same format as ``creator``."""

    name: Optional[str] = None
    """Full resource name of the endpoint, in the form
    ``workspaces/{workspace_id}/endpoints/{endpoint_id}``. On create, the server composes it from
    ``parent`` and ``endpoint_id`` and ignores any value supplied in the request body."""

    replica_count: Optional[int] = None
    """Deprecated: use ``target_qps`` to size the endpoint by query throughput instead. The
    client-supplied desired number of replicas for the endpoint, applied at create/update time.
    Mutually exclusive with ``target_qps``."""

    scaling_info: Optional[EndpointScalingInfo] = None
    """Scaling information for the endpoint"""

    target_qps: Optional[int] = None
    """Target QPS for the endpoint. Mutually exclusive with ``replica_count``. Best-effort; the system
    does not guarantee this QPS will be achieved. Responses report the requested value in
    ``scaling_info.requested_target_qps``."""

    throughput_info: Optional[EndpointThroughputInfo] = None
    """Throughput information for the endpoint"""

    update_time: Optional[Timestamp] = None
    """Time the endpoint was last updated."""

    usage_policy_id: Optional[str] = None
    """ID of the usage policy to apply to the endpoint. The server treats it as the same setting as
    ``budget_policy_id``, so set only one of the two."""

    warnings: Optional[List[EndpointWarning]] = None
    """Advisory warnings about the endpoint's indexes that can limit its query throughput, covering
    only the indexes the caller can access. Returned only by ``GetEndpoint`` when the request sets
    ``include_warnings``, and only for a Standard endpoint with a Target QPS set. Can be empty."""

    def as_dict(self) -> dict:
        """Serializes the Endpoint into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.budget_policy_id is not None:
            body["budget_policy_id"] = self.budget_policy_id
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.creator is not None:
            body["creator"] = self.creator
        if self.custom_tags:
            body["custom_tags"] = [v.as_dict() for v in self.custom_tags]
        if self.effective_budget_policy_id is not None:
            body["effective_budget_policy_id"] = self.effective_budget_policy_id
        if self.endpoint_status:
            body["endpoint_status"] = self.endpoint_status.as_dict()
        if self.endpoint_type is not None:
            body["endpoint_type"] = self.endpoint_type.value
        if self.guidance:
            body["guidance"] = self.guidance.as_dict()
        if self.id is not None:
            body["id"] = self.id
        if self.index_count is not None:
            body["index_count"] = self.index_count
        if self.last_updated_user is not None:
            body["last_updated_user"] = self.last_updated_user
        if self.name is not None:
            body["name"] = self.name
        if self.replica_count is not None:
            body["replica_count"] = self.replica_count
        if self.scaling_info:
            body["scaling_info"] = self.scaling_info.as_dict()
        if self.target_qps is not None:
            body["target_qps"] = self.target_qps
        if self.throughput_info:
            body["throughput_info"] = self.throughput_info.as_dict()
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        if self.usage_policy_id is not None:
            body["usage_policy_id"] = self.usage_policy_id
        if self.warnings:
            body["warnings"] = [v.as_dict() for v in self.warnings]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Endpoint into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.budget_policy_id is not None:
            body["budget_policy_id"] = self.budget_policy_id
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.creator is not None:
            body["creator"] = self.creator
        if self.custom_tags:
            body["custom_tags"] = self.custom_tags
        if self.effective_budget_policy_id is not None:
            body["effective_budget_policy_id"] = self.effective_budget_policy_id
        if self.endpoint_status:
            body["endpoint_status"] = self.endpoint_status
        if self.endpoint_type is not None:
            body["endpoint_type"] = self.endpoint_type
        if self.guidance:
            body["guidance"] = self.guidance
        if self.id is not None:
            body["id"] = self.id
        if self.index_count is not None:
            body["index_count"] = self.index_count
        if self.last_updated_user is not None:
            body["last_updated_user"] = self.last_updated_user
        if self.name is not None:
            body["name"] = self.name
        if self.replica_count is not None:
            body["replica_count"] = self.replica_count
        if self.scaling_info:
            body["scaling_info"] = self.scaling_info
        if self.target_qps is not None:
            body["target_qps"] = self.target_qps
        if self.throughput_info:
            body["throughput_info"] = self.throughput_info
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.usage_policy_id is not None:
            body["usage_policy_id"] = self.usage_policy_id
        if self.warnings:
            body["warnings"] = self.warnings
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Endpoint:
        """Deserializes the Endpoint from a dictionary."""
        return cls(
            budget_policy_id=d.get("budget_policy_id", None),
            create_time=_timestamp(d, "create_time"),
            creator=d.get("creator", None),
            custom_tags=_repeated_dict(d, "custom_tags", CustomTag),
            effective_budget_policy_id=d.get("effective_budget_policy_id", None),
            endpoint_status=_from_dict(d, "endpoint_status", EndpointStatus),
            endpoint_type=_enum(d, "endpoint_type", EndpointType),
            guidance=_from_dict(d, "guidance", EndpointGuidance),
            id=d.get("id", None),
            index_count=d.get("index_count", None),
            last_updated_user=d.get("last_updated_user", None),
            name=d.get("name", None),
            replica_count=d.get("replica_count", None),
            scaling_info=_from_dict(d, "scaling_info", EndpointScalingInfo),
            target_qps=d.get("target_qps", None),
            throughput_info=_from_dict(d, "throughput_info", EndpointThroughputInfo),
            update_time=_timestamp(d, "update_time"),
            usage_policy_id=d.get("usage_policy_id", None),
            warnings=_repeated_dict(d, "warnings", EndpointWarning),
        )


@dataclass
class EndpointGuidance:
    """Guidance that applies to an AI Search endpoint."""

    applicable_types: Optional[List[GuidanceType]] = None
    """Guidance types that can apply to this endpoint's type. Empty for Storage Optimized endpoints.
    When the endpoint's Target QPS can't be read, the Target QPS types (``TARGET_QPS_NOT_SET``,
    ``RAISE_TARGET_QPS``, ``REDUCE_TARGET_QPS`` and ``NEAR_TARGET_QPS``) are left out."""

    target_qps_increase: Optional[TargetQpsIncreaseRecommendation] = None
    """A higher or starting Target QPS for the endpoint's recent query traffic. Set only when the
    request sets ``include_target_qps_recommendation``; best effort, so it can be unset even then."""

    target_qps_recommendation: Optional[TargetQpsRecommendation] = None
    """A lower Target QPS that would still serve the endpoint's recent peak query traffic. Set only
    when the request sets ``include_target_qps_recommendation``; best effort, so it can be unset
    even then."""

    target_qps_update_time: Optional[Timestamp] = None
    """When Target QPS was last changed. Unset when it has never been changed or the time is not
    available."""

    def as_dict(self) -> dict:
        """Serializes the EndpointGuidance into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.applicable_types:
            body["applicable_types"] = [v.value for v in self.applicable_types]
        if self.target_qps_increase:
            body["target_qps_increase"] = self.target_qps_increase.as_dict()
        if self.target_qps_recommendation:
            body["target_qps_recommendation"] = self.target_qps_recommendation.as_dict()
        if self.target_qps_update_time is not None:
            body["target_qps_update_time"] = self.target_qps_update_time.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EndpointGuidance into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.applicable_types:
            body["applicable_types"] = self.applicable_types
        if self.target_qps_increase:
            body["target_qps_increase"] = self.target_qps_increase
        if self.target_qps_recommendation:
            body["target_qps_recommendation"] = self.target_qps_recommendation
        if self.target_qps_update_time is not None:
            body["target_qps_update_time"] = self.target_qps_update_time
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EndpointGuidance:
        """Deserializes the EndpointGuidance from a dictionary."""
        return cls(
            applicable_types=_repeated_enum(d, "applicable_types", GuidanceType),
            target_qps_increase=_from_dict(d, "target_qps_increase", TargetQpsIncreaseRecommendation),
            target_qps_recommendation=_from_dict(d, "target_qps_recommendation", TargetQpsRecommendation),
            target_qps_update_time=_timestamp(d, "target_qps_update_time"),
        )


@dataclass
class EndpointMetric:
    """An endpoint metric, optionally narrowed by labels or a percentile."""

    name: str
    """Metric name, such as ``IndexRequestCount`` or ``IndexRequestLatency``. An unknown name fails the
    request with an error that lists the available names. Not every metric is available on every
    endpoint; requesting one that isn't fails the request."""

    labels: Optional[List[EndpointMetricLabel]] = None
    """Labels that restrict the metric to matching series and split it by their values. Endpoint-level
    metrics, such as ``EndpointHealthStatus``, and peak metrics accept no labels."""

    percentile: Optional[float] = None
    """Percentile, required for the latency metrics ``IndexRequestLatency`` and
    ``IndexRequestPhaseLatency``. One of 0.5, 0.75, 0.9, 0.95, or 0.99."""

    def as_dict(self) -> dict:
        """Serializes the EndpointMetric into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.labels:
            body["labels"] = [v.as_dict() for v in self.labels]
        if self.name is not None:
            body["name"] = self.name
        if self.percentile is not None:
            body["percentile"] = self.percentile
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EndpointMetric into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.labels:
            body["labels"] = self.labels
        if self.name is not None:
            body["name"] = self.name
        if self.percentile is not None:
            body["percentile"] = self.percentile
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EndpointMetric:
        """Deserializes the EndpointMetric from a dictionary."""
        return cls(
            labels=_repeated_dict(d, "labels", EndpointMetricLabel),
            name=d.get("name", None),
            percentile=d.get("percentile", None),
        )


@dataclass
class EndpointMetricLabel:
    """A label that narrows and splits an endpoint metric."""

    name: str
    """Label name, such as ``index_name``, ``request_path``, ``query_type`` or ``response_code``.
    Supported labels depend on the metric."""

    value: str
    """In a request, an RE2 regular expression the label value must fully match. The label also splits
    the result by its values, so ``.+`` returns one series per value. ``operation`` and ``reason``
    accept only ``.+``, ``.*``, or their values joined by ``|``, such as ``UPDATE|DELETE``. In a
    response, the label value of the series."""

    def as_dict(self) -> dict:
        """Serializes the EndpointMetricLabel into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EndpointMetricLabel into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EndpointMetricLabel:
        """Deserializes the EndpointMetricLabel from a dictionary."""
        return cls(name=d.get("name", None), value=d.get("value", None))


@dataclass
class EndpointMetricPoint:
    """One data point of an endpoint metric series."""

    sample_time: Optional[Timestamp] = None
    """Time of the data point."""

    value: Optional[float] = None
    """Value of the metric at ``sample_time``."""

    def as_dict(self) -> dict:
        """Serializes the EndpointMetricPoint into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.sample_time is not None:
            body["sample_time"] = self.sample_time.ToJsonString()
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EndpointMetricPoint into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.sample_time is not None:
            body["sample_time"] = self.sample_time
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EndpointMetricPoint:
        """Deserializes the EndpointMetricPoint from a dictionary."""
        return cls(sample_time=_timestamp(d, "sample_time"), value=d.get("value", None))


@dataclass
class EndpointMetricSeries:
    """One time series of an endpoint metric."""

    metric: Optional[EndpointMetric] = None
    """The metric this series was computed for, with the label values that identify the series."""

    points: Optional[List[EndpointMetricPoint]] = None
    """Data points of the series, in time order."""

    def as_dict(self) -> dict:
        """Serializes the EndpointMetricSeries into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metric:
            body["metric"] = self.metric.as_dict()
        if self.points:
            body["points"] = [v.as_dict() for v in self.points]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EndpointMetricSeries into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metric:
            body["metric"] = self.metric
        if self.points:
            body["points"] = self.points
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EndpointMetricSeries:
        """Deserializes the EndpointMetricSeries from a dictionary."""
        return cls(
            metric=_from_dict(d, "metric", EndpointMetric), points=_repeated_dict(d, "points", EndpointMetricPoint)
        )


@dataclass
class EndpointScalingInfo:
    """Scaling information for a Standard endpoint: the current scaling state, the requested QPS
    target, and the progress of an in-progress scaling change."""

    delayed_reason: Optional[EndpointScalingInfoDelayReason] = None
    """Reason the in-progress scaling change is delayed. When set, ``estimated_completion_time`` is
    unset. Unset when the change is not delayed or no scaling change is in progress."""

    estimated_completion_time: Optional[Timestamp] = None
    """Estimated time at which the in-progress scaling change will complete. The estimate may change as
    the scaling change progresses. Unset when no scaling change is in progress, when no current
    estimate is available, or when the change is delayed (see ``delayed_reason``)."""

    index_initialization_percentage: Optional[int] = None
    """Percentage of index initialization completed, from 0 to 100. Set only during the
    ``INITIALIZING_INDEX`` phase; unset in other phases or when progress is not available."""

    phase: Optional[EndpointScalingInfoPhase] = None
    """Current phase of the in-progress scaling change. Unset when no scaling change is in progress or
    the phase is not available."""

    requested_target_qps: Optional[int] = None
    """The requested QPS target for the endpoint. Best-effort; the system does not guarantee this QPS
    will be achieved."""

    state: Optional[ScalingChangeState] = None
    """The current state of the scaling change request."""

    target_qps_change_allowed_after_time: Optional[Timestamp] = None
    """Earliest time a new Target QPS change is accepted. Set only while a scaling change is in
    progress, the change lock is on, and the endpoint has a recorded last throughput change; may be
    in the past once the lock has expired."""

    def as_dict(self) -> dict:
        """Serializes the EndpointScalingInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.delayed_reason is not None:
            body["delayed_reason"] = self.delayed_reason.value
        if self.estimated_completion_time is not None:
            body["estimated_completion_time"] = self.estimated_completion_time.ToJsonString()
        if self.index_initialization_percentage is not None:
            body["index_initialization_percentage"] = self.index_initialization_percentage
        if self.phase is not None:
            body["phase"] = self.phase.value
        if self.requested_target_qps is not None:
            body["requested_target_qps"] = self.requested_target_qps
        if self.state is not None:
            body["state"] = self.state.value
        if self.target_qps_change_allowed_after_time is not None:
            body["target_qps_change_allowed_after_time"] = self.target_qps_change_allowed_after_time.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EndpointScalingInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.delayed_reason is not None:
            body["delayed_reason"] = self.delayed_reason
        if self.estimated_completion_time is not None:
            body["estimated_completion_time"] = self.estimated_completion_time
        if self.index_initialization_percentage is not None:
            body["index_initialization_percentage"] = self.index_initialization_percentage
        if self.phase is not None:
            body["phase"] = self.phase
        if self.requested_target_qps is not None:
            body["requested_target_qps"] = self.requested_target_qps
        if self.state is not None:
            body["state"] = self.state
        if self.target_qps_change_allowed_after_time is not None:
            body["target_qps_change_allowed_after_time"] = self.target_qps_change_allowed_after_time
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EndpointScalingInfo:
        """Deserializes the EndpointScalingInfo from a dictionary."""
        return cls(
            delayed_reason=_enum(d, "delayed_reason", EndpointScalingInfoDelayReason),
            estimated_completion_time=_timestamp(d, "estimated_completion_time"),
            index_initialization_percentage=d.get("index_initialization_percentage", None),
            phase=_enum(d, "phase", EndpointScalingInfoPhase),
            requested_target_qps=_int64(d, "requested_target_qps"),
            state=_enum(d, "state", ScalingChangeState),
            target_qps_change_allowed_after_time=_timestamp(d, "target_qps_change_allowed_after_time"),
        )


class EndpointScalingInfoDelayReason(Enum):
    """Reason an in-progress scaling change is delayed."""

    CAPACITY_UNAVAILABLE = "CAPACITY_UNAVAILABLE"
    SCALE_DOWN_BLOCKED = "SCALE_DOWN_BLOCKED"
    TAKING_LONGER_THAN_EXPECTED = "TAKING_LONGER_THAN_EXPECTED"


class EndpointScalingInfoPhase(Enum):
    """Phase of an in-progress scaling change."""

    ADJUSTING_CAPACITY = "ADJUSTING_CAPACITY"
    ESTIMATING = "ESTIMATING"
    FINALIZING = "FINALIZING"
    INITIALIZING_INDEX = "INITIALIZING_INDEX"


@dataclass
class EndpointStatus:
    """Lifecycle and health state of an AI Search endpoint, along with any human-readable detail about
    that state."""

    message: Optional[str] = None
    """Human-readable detail about the endpoint's current state or the reason for a state transition."""

    state: Optional[EndpointStatusState] = None
    """Current lifecycle state of the endpoint. See ``State`` for the meaning of each value."""

    def as_dict(self) -> dict:
        """Serializes the EndpointStatus into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.message is not None:
            body["message"] = self.message
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EndpointStatus into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.message is not None:
            body["message"] = self.message
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EndpointStatus:
        """Deserializes the EndpointStatus from a dictionary."""
        return cls(message=d.get("message", None), state=_enum(d, "state", EndpointStatusState))


class EndpointStatusState(Enum):
    """Lifecycle state of an AI Search endpoint, used by both Standard and Storage Optimized SKUs."""

    DELETED = "DELETED"
    OFFLINE = "OFFLINE"
    ONLINE = "ONLINE"
    PROVISIONING = "PROVISIONING"
    RED_STATE = "RED_STATE"
    STARTING = "STARTING"
    STOPPED = "STOPPED"
    STOPPING = "STOPPING"
    YELLOW_STATE = "YELLOW_STATE"


@dataclass
class EndpointThroughputInfo:
    """Throughput information for an AI Search endpoint, including requested and current concurrency
    settings."""

    change_request_message: Optional[str] = None
    """Additional information about the throughput change request"""

    change_request_state: Optional[ThroughputChangeRequestState] = None
    """The state of the most recent throughput change request"""

    current_concurrency: Optional[float] = None
    """The current concurrency (total CPU) allocated to the endpoint"""

    current_concurrency_utilization_percentage: Optional[float] = None
    """The current utilization of concurrency as a percentage (0-100)"""

    current_num_replicas: Optional[int] = None
    """The current number of replicas allocated to the endpoint"""

    maximum_concurrency_allowed: Optional[float] = None
    """The maximum concurrency allowed for this endpoint"""

    minimal_concurrency_allowed: Optional[float] = None
    """The minimum concurrency allowed for this endpoint"""

    requested_concurrency: Optional[float] = None
    """The requested concurrency (total CPU) for the endpoint"""

    requested_num_replicas: Optional[int] = None
    """The requested number of replicas for the endpoint"""

    def as_dict(self) -> dict:
        """Serializes the EndpointThroughputInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.change_request_message is not None:
            body["change_request_message"] = self.change_request_message
        if self.change_request_state is not None:
            body["change_request_state"] = self.change_request_state.value
        if self.current_concurrency is not None:
            body["current_concurrency"] = self.current_concurrency
        if self.current_concurrency_utilization_percentage is not None:
            body["current_concurrency_utilization_percentage"] = self.current_concurrency_utilization_percentage
        if self.current_num_replicas is not None:
            body["current_num_replicas"] = self.current_num_replicas
        if self.maximum_concurrency_allowed is not None:
            body["maximum_concurrency_allowed"] = self.maximum_concurrency_allowed
        if self.minimal_concurrency_allowed is not None:
            body["minimal_concurrency_allowed"] = self.minimal_concurrency_allowed
        if self.requested_concurrency is not None:
            body["requested_concurrency"] = self.requested_concurrency
        if self.requested_num_replicas is not None:
            body["requested_num_replicas"] = self.requested_num_replicas
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EndpointThroughputInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.change_request_message is not None:
            body["change_request_message"] = self.change_request_message
        if self.change_request_state is not None:
            body["change_request_state"] = self.change_request_state
        if self.current_concurrency is not None:
            body["current_concurrency"] = self.current_concurrency
        if self.current_concurrency_utilization_percentage is not None:
            body["current_concurrency_utilization_percentage"] = self.current_concurrency_utilization_percentage
        if self.current_num_replicas is not None:
            body["current_num_replicas"] = self.current_num_replicas
        if self.maximum_concurrency_allowed is not None:
            body["maximum_concurrency_allowed"] = self.maximum_concurrency_allowed
        if self.minimal_concurrency_allowed is not None:
            body["minimal_concurrency_allowed"] = self.minimal_concurrency_allowed
        if self.requested_concurrency is not None:
            body["requested_concurrency"] = self.requested_concurrency
        if self.requested_num_replicas is not None:
            body["requested_num_replicas"] = self.requested_num_replicas
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EndpointThroughputInfo:
        """Deserializes the EndpointThroughputInfo from a dictionary."""
        return cls(
            change_request_message=d.get("change_request_message", None),
            change_request_state=_enum(d, "change_request_state", ThroughputChangeRequestState),
            current_concurrency=d.get("current_concurrency", None),
            current_concurrency_utilization_percentage=d.get("current_concurrency_utilization_percentage", None),
            current_num_replicas=d.get("current_num_replicas", None),
            maximum_concurrency_allowed=d.get("maximum_concurrency_allowed", None),
            minimal_concurrency_allowed=d.get("minimal_concurrency_allowed", None),
            requested_concurrency=d.get("requested_concurrency", None),
            requested_num_replicas=d.get("requested_num_replicas", None),
        )


class EndpointType(Enum):
    """Type of endpoint."""

    STANDARD = "STANDARD"
    STORAGE_OPTIMIZED = "STORAGE_OPTIMIZED"


@dataclass
class EndpointWarning:
    """Advisory warning about an AI Search endpoint: a non-fatal condition that can limit the
    endpoint's query throughput, such as an index that can't use the network-optimized query route."""

    index_names: Optional[List[str]] = None
    """Full names of the indexes the warning applies to, limited to indexes the caller can access."""

    message: Optional[str] = None
    """Human-readable detail about the warning, when available."""

    status_code: Optional[WarningStatusCode] = None
    """Status code categorizing the warning."""

    def as_dict(self) -> dict:
        """Serializes the EndpointWarning into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.index_names:
            body["index_names"] = [v for v in self.index_names]
        if self.message is not None:
            body["message"] = self.message
        if self.status_code is not None:
            body["status_code"] = self.status_code.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EndpointWarning into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.index_names:
            body["index_names"] = self.index_names
        if self.message is not None:
            body["message"] = self.message
        if self.status_code is not None:
            body["status_code"] = self.status_code
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EndpointWarning:
        """Deserializes the EndpointWarning from a dictionary."""
        return cls(
            index_names=d.get("index_names", None),
            message=d.get("message", None),
            status_code=_enum(d, "status_code", WarningStatusCode),
        )


@dataclass
class FacetResultData:
    """Facet aggregation rows returned by a query."""

    facet_array: Optional[List[List[any]]] = None
    """Facet rows; each row is ``[facet_column_name, value_or_range, count]``."""

    facet_row_count: Optional[int] = None
    """Number of facet rows returned."""

    def as_dict(self) -> dict:
        """Serializes the FacetResultData into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.facet_array:
            body["facet_array"] = [v for v in self.facet_array]
        if self.facet_row_count is not None:
            body["facet_row_count"] = self.facet_row_count
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FacetResultData into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.facet_array:
            body["facet_array"] = self.facet_array
        if self.facet_row_count is not None:
            body["facet_row_count"] = self.facet_row_count
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FacetResultData:
        """Deserializes the FacetResultData from a dictionary."""
        return cls(facet_array=d.get("facet_array", None), facet_row_count=d.get("facet_row_count", None))


class GuidanceType(Enum):
    """Type of guidance that can apply to an endpoint."""

    EDUCATION = "EDUCATION"
    EMBEDDING_BOTTLENECK = "EMBEDDING_BOTTLENECK"
    EXPENSIVE_QUERY_SHAPE = "EXPENSIVE_QUERY_SHAPE"
    NEAR_TARGET_QPS = "NEAR_TARGET_QPS"
    PAT_AUTH = "PAT_AUTH"
    RAISE_TARGET_QPS = "RAISE_TARGET_QPS"
    REDUCE_TARGET_QPS = "REDUCE_TARGET_QPS"
    TARGET_QPS_NOT_SET = "TARGET_QPS_NOT_SET"
    WORKSPACE_ROUTE_LIMIT = "WORKSPACE_ROUTE_LIMIT"


@dataclass
class Index:
    """An AI Search index — a searchable collection of vectors and metadata hosted on an AI Search
    endpoint. Indexes are children of endpoints; customers create, get, list, and delete them. The
    ``{index}`` segment of the resource name is the index's Unity Catalog table name."""

    primary_key: str
    """Name of the column that uniquely identifies each row. It must exist in the source table (Delta
    Sync) or in ``schema_json`` (Direct Access) and cannot be the embedding source or vector column.
    Set on create and immutable thereafter."""

    index_type: IndexType
    """Type of index. A ``DELTA_SYNC`` index is kept in sync with a source Delta table; a
    ``DIRECT_ACCESS`` index holds rows that you write through UpsertData and RemoveData. Set on
    create and immutable thereafter."""

    creator: Optional[str] = None
    """Creator of the index."""

    delta_sync_index_spec: Optional[DeltaSyncIndexSpec] = None
    """Specification for a Delta Sync index. Set when ``index_type`` is ``DELTA_SYNC``."""

    direct_access_index_spec: Optional[DirectAccessIndexSpec] = None
    """Specification for a Direct Access index. Set when ``index_type`` is ``DIRECT_ACCESS``."""

    endpoint: Optional[str] = None
    """Name of the endpoint associated with the index. Ignored on create — the endpoint is taken from
    ``CreateIndexRequest.parent``; populated only on output."""

    index_subtype: Optional[IndexSubtype] = None
    """Subtype of the index. Use ``HYBRID`` for vector and hybrid search, or ``FULL_TEXT`` for
    keyword-only search without embeddings; ``VECTOR`` is not a supported create value. Set on
    create and immutable thereafter."""

    name: Optional[str] = None
    """Name of the AI Search index. Server-assigned full resource path
    (``workspaces/{workspace}/endpoints/{endpoint}/indexes/{index}``) on output, where ``{index}``
    is the index's Unity Catalog table name. On create, the user-supplied UC table name is conveyed
    via ``CreateIndexRequest.index_id``; the server composes the full ``name`` and returns it on the
    response."""

    status: Optional[IndexStatus] = None
    """Current status of the index."""

    def as_dict(self) -> dict:
        """Serializes the Index into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.creator is not None:
            body["creator"] = self.creator
        if self.delta_sync_index_spec:
            body["delta_sync_index_spec"] = self.delta_sync_index_spec.as_dict()
        if self.direct_access_index_spec:
            body["direct_access_index_spec"] = self.direct_access_index_spec.as_dict()
        if self.endpoint is not None:
            body["endpoint"] = self.endpoint
        if self.index_subtype is not None:
            body["index_subtype"] = self.index_subtype.value
        if self.index_type is not None:
            body["index_type"] = self.index_type.value
        if self.name is not None:
            body["name"] = self.name
        if self.primary_key is not None:
            body["primary_key"] = self.primary_key
        if self.status:
            body["status"] = self.status.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Index into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.creator is not None:
            body["creator"] = self.creator
        if self.delta_sync_index_spec:
            body["delta_sync_index_spec"] = self.delta_sync_index_spec
        if self.direct_access_index_spec:
            body["direct_access_index_spec"] = self.direct_access_index_spec
        if self.endpoint is not None:
            body["endpoint"] = self.endpoint
        if self.index_subtype is not None:
            body["index_subtype"] = self.index_subtype
        if self.index_type is not None:
            body["index_type"] = self.index_type
        if self.name is not None:
            body["name"] = self.name
        if self.primary_key is not None:
            body["primary_key"] = self.primary_key
        if self.status:
            body["status"] = self.status
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Index:
        """Deserializes the Index from a dictionary."""
        return cls(
            creator=d.get("creator", None),
            delta_sync_index_spec=_from_dict(d, "delta_sync_index_spec", DeltaSyncIndexSpec),
            direct_access_index_spec=_from_dict(d, "direct_access_index_spec", DirectAccessIndexSpec),
            endpoint=d.get("endpoint", None),
            index_subtype=_enum(d, "index_subtype", IndexSubtype),
            index_type=_enum(d, "index_type", IndexType),
            name=d.get("name", None),
            primary_key=d.get("primary_key", None),
            status=_from_dict(d, "status", IndexStatus),
        )


@dataclass
class IndexStatus:
    """Lifecycle and health state of an AI Search index, along with human-readable detail about that
    state and basic indexing progress."""

    detailed_state: Optional[IndexStatusState] = None
    """Lifecycle and ingestion state. An online index can still have a failed update."""

    index_url: Optional[str] = None
    """Index API URL used to perform operations on the index."""

    indexed_row_count: Optional[int] = None
    """Number of rows indexed."""

    message: Optional[str] = None
    """Human-readable detail about the index's current state."""

    ready: Optional[bool] = None
    """Whether the index can serve queries. After CreateIndex, poll GetIndex until true; message
    describes progress. This does not guarantee freshness or update success; check detailed_state
    for update failures."""

    def as_dict(self) -> dict:
        """Serializes the IndexStatus into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.detailed_state is not None:
            body["detailed_state"] = self.detailed_state.value
        if self.index_url is not None:
            body["index_url"] = self.index_url
        if self.indexed_row_count is not None:
            body["indexed_row_count"] = self.indexed_row_count
        if self.message is not None:
            body["message"] = self.message
        if self.ready is not None:
            body["ready"] = self.ready
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IndexStatus into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.detailed_state is not None:
            body["detailed_state"] = self.detailed_state
        if self.index_url is not None:
            body["index_url"] = self.index_url
        if self.indexed_row_count is not None:
            body["indexed_row_count"] = self.indexed_row_count
        if self.message is not None:
            body["message"] = self.message
        if self.ready is not None:
            body["ready"] = self.ready
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IndexStatus:
        """Deserializes the IndexStatus from a dictionary."""
        return cls(
            detailed_state=_enum(d, "detailed_state", IndexStatusState),
            index_url=d.get("index_url", None),
            indexed_row_count=_int64(d, "indexed_row_count"),
            message=d.get("message", None),
            ready=d.get("ready", None),
        )


class IndexStatusState(Enum):
    """Detailed lifecycle state of the index."""

    DOWNLOADING = "DOWNLOADING"
    OFFLINE = "OFFLINE"
    OFFLINE_FAILED = "OFFLINE_FAILED"
    ONLINE = "ONLINE"
    ONLINE_CONTINUOUS_UPDATE = "ONLINE_CONTINUOUS_UPDATE"
    ONLINE_DIRECT_ACCESS = "ONLINE_DIRECT_ACCESS"
    ONLINE_NO_PENDING_UPDATE = "ONLINE_NO_PENDING_UPDATE"
    ONLINE_PIPELINE_FAILED = "ONLINE_PIPELINE_FAILED"
    ONLINE_TRIGGERED_UPDATE = "ONLINE_TRIGGERED_UPDATE"
    ONLINE_UPDATING_PIPELINE_RESOURCES = "ONLINE_UPDATING_PIPELINE_RESOURCES"
    PROVISIONING = "PROVISIONING"
    PROVISIONING_ENDPOINT = "PROVISIONING_ENDPOINT"
    PROVISIONING_INDEX = "PROVISIONING_INDEX"
    PROVISIONING_INITIAL_SNAPSHOT = "PROVISIONING_INITIAL_SNAPSHOT"
    PROVISIONING_PIPELINE_RESOURCES = "PROVISIONING_PIPELINE_RESOURCES"


class IndexSubtype(Enum):
    """The subtype of the AI Search index, determining the indexing and retrieval strategy.

    - ``VECTOR``: Not a supported create value — do not select it. Use ``HYBRID`` (vector + hybrid
      search) or ``FULL_TEXT`` (full-text only). It is the proto2 default (``= 0``) solely to mirror
      the legacy ``index_v2.proto`` enum value-for-value; it is not an offered index subtype.
    - ``FULL_TEXT``: An index that uses full-text search without vector embeddings.
    - ``HYBRID``: An index that uses vector embeddings for similarity search and hybrid search."""

    FULL_TEXT = "FULL_TEXT"
    HYBRID = "HYBRID"
    VECTOR = "VECTOR"


class IndexType(Enum):
    """There are 2 types of AI Search indexes:

    - ``DELTA_SYNC``: An index that automatically syncs with a source Delta Table, automatically and
      incrementally updating the index as the underlying data in the Delta Table changes.
    - ``DIRECT_ACCESS``: An index that supports direct read and write of vectors and metadata
      through our REST and SDK APIs. With this model, the user manages index updates."""

    DELTA_SYNC = "DELTA_SYNC"
    DIRECT_ACCESS = "DIRECT_ACCESS"


@dataclass
class ListEndpointsResponse:
    """Response for ListEndpoints carrying the page of endpoints and an optional continuation token."""

    endpoints: Optional[List[Endpoint]] = None
    """The endpoints in the workspace."""

    next_page_token: Optional[str] = None
    """A token that can be used to get the next page of results. Empty when there are no more results."""

    def as_dict(self) -> dict:
        """Serializes the ListEndpointsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.endpoints:
            body["endpoints"] = [v.as_dict() for v in self.endpoints]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListEndpointsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.endpoints:
            body["endpoints"] = self.endpoints
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListEndpointsResponse:
        """Deserializes the ListEndpointsResponse from a dictionary."""
        return cls(endpoints=_repeated_dict(d, "endpoints", Endpoint), next_page_token=d.get("next_page_token", None))


@dataclass
class ListIndexesResponse:
    """Response for ListIndexes carrying the page of indexes and an optional continuation token."""

    indexes: Optional[List[Index]] = None
    """The indexes on the endpoint. The field is named ``indexes`` (not the irregular plural
    ``indices``) to satisfy core::0132, which derives the response field name from the ListIndexes
    method. core::0158::response-plural-first-field independently computes the resource plural as
    ``indices`` and is satisfied via a scoped field exception below."""

    next_page_token: Optional[str] = None
    """A token that can be used to get the next page of results. Empty when there are no more results."""

    def as_dict(self) -> dict:
        """Serializes the ListIndexesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.indexes:
            body["indexes"] = [v.as_dict() for v in self.indexes]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListIndexesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.indexes:
            body["indexes"] = self.indexes
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListIndexesResponse:
        """Deserializes the ListIndexesResponse from a dictionary."""
        return cls(indexes=_repeated_dict(d, "indexes", Index), next_page_token=d.get("next_page_token", None))


@dataclass
class MetricsEndpointResponse:
    """The metric series read for an AI Search endpoint over the requested time range."""

    next_page_token: Optional[str] = None
    """A token that can be used to get the next page of results. Empty when there are no more results."""

    series: Optional[List[EndpointMetricSeries]] = None
    """One series for each requested metric and each combination of label values it was split by."""

    def as_dict(self) -> dict:
        """Serializes the MetricsEndpointResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.series:
            body["series"] = [v.as_dict() for v in self.series]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MetricsEndpointResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.series:
            body["series"] = self.series
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MetricsEndpointResponse:
        """Deserializes the MetricsEndpointResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None), series=_repeated_dict(d, "series", EndpointMetricSeries)
        )


class PipelineType(Enum):
    """Pipeline execution mode for a Delta Sync index. Required on create for Delta Sync indexes; the
    legacy backend rejects an unset value with INVALID_PARAMETER_VALUE.

    - ``TRIGGERED``: the pipeline stops after refreshing the source table once, using the data
      available when the update started.
    - ``CONTINUOUS``: the pipeline processes new data as it arrives in the source table to keep the
      index fresh."""

    CONTINUOUS = "CONTINUOUS"
    TRIGGERED = "TRIGGERED"


@dataclass
class QueryIndexResponse:
    """Response for QueryIndex carrying the matched rows and their column metadata."""

    facet_result: Optional[FacetResultData] = None
    """Facet aggregation rows, when facets were requested."""

    manifest: Optional[ResultManifest] = None
    """Metadata describing the result columns."""

    result: Optional[ResultData] = None
    """The matched result rows."""

    def as_dict(self) -> dict:
        """Serializes the QueryIndexResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.facet_result:
            body["facet_result"] = self.facet_result.as_dict()
        if self.manifest:
            body["manifest"] = self.manifest.as_dict()
        if self.result:
            body["result"] = self.result.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the QueryIndexResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.facet_result:
            body["facet_result"] = self.facet_result
        if self.manifest:
            body["manifest"] = self.manifest
        if self.result:
            body["result"] = self.result
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> QueryIndexResponse:
        """Deserializes the QueryIndexResponse from a dictionary."""
        return cls(
            facet_result=_from_dict(d, "facet_result", FacetResultData),
            manifest=_from_dict(d, "manifest", ResultManifest),
            result=_from_dict(d, "result", ResultData),
        )


@dataclass
class RemoveDataResponse:
    """Response for RemoveData."""

    result: Optional[DataModificationResult] = None
    """Per-row outcome of the delete."""

    status: Optional[DataModificationStatus] = None
    """Overall status of the delete: ``SUCCESS`` when every row was removed, ``PARTIAL_SUCCESS`` when
    some rows failed (see ``result.failed_primary_keys``), or ``FAILURE`` when the operation failed."""

    def as_dict(self) -> dict:
        """Serializes the RemoveDataResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.result:
            body["result"] = self.result.as_dict()
        if self.status is not None:
            body["status"] = self.status.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RemoveDataResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.result:
            body["result"] = self.result
        if self.status is not None:
            body["status"] = self.status
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RemoveDataResponse:
        """Deserializes the RemoveDataResponse from a dictionary."""
        return cls(
            result=_from_dict(d, "result", DataModificationResult), status=_enum(d, "status", DataModificationStatus)
        )


@dataclass
class RerankerConfig:
    """Configuration for reranking query results with a reranker model."""

    model: Optional[str] = None
    """Reranker identifier: "databricks_reranker" for the base model, or a Model Serving endpoint name
    when ``model_type`` is MODEL_TYPE_FINETUNED."""

    model_type: Optional[RerankerConfigModelType] = None
    """Discriminator for how ``model`` is interpreted."""

    parameters: Optional[RerankerConfigRerankerParameters] = None
    """Parameters controlling reranking."""

    def as_dict(self) -> dict:
        """Serializes the RerankerConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model is not None:
            body["model"] = self.model
        if self.model_type is not None:
            body["model_type"] = self.model_type.value
        if self.parameters:
            body["parameters"] = self.parameters.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RerankerConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model is not None:
            body["model"] = self.model
        if self.model_type is not None:
            body["model_type"] = self.model_type
        if self.parameters:
            body["parameters"] = self.parameters
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RerankerConfig:
        """Deserializes the RerankerConfig from a dictionary."""
        return cls(
            model=d.get("model", None),
            model_type=_enum(d, "model_type", RerankerConfigModelType),
            parameters=_from_dict(d, "parameters", RerankerConfigRerankerParameters),
        )


class RerankerConfigModelType(Enum):
    """How the ``model`` field is interpreted."""

    MODEL_TYPE_BASE = "MODEL_TYPE_BASE"
    MODEL_TYPE_FINETUNED = "MODEL_TYPE_FINETUNED"


@dataclass
class RerankerConfigRerankerParameters:
    """Parameters controlling how the reranker processes results."""

    columns_to_rerank: Optional[List[str]] = None
    """Columns whose values are concatenated and sent to the reranker."""

    def as_dict(self) -> dict:
        """Serializes the RerankerConfigRerankerParameters into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.columns_to_rerank:
            body["columns_to_rerank"] = [v for v in self.columns_to_rerank]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RerankerConfigRerankerParameters into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.columns_to_rerank:
            body["columns_to_rerank"] = self.columns_to_rerank
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RerankerConfigRerankerParameters:
        """Deserializes the RerankerConfigRerankerParameters from a dictionary."""
        return cls(columns_to_rerank=d.get("columns_to_rerank", None))


@dataclass
class ResultData:
    """The rows of a query result set."""

    data_array: Optional[List[List[any]]] = None
    """Result rows; each row is a list of column values aligned with the manifest columns."""

    row_count: Optional[int] = None
    """Number of rows in the result set."""

    def as_dict(self) -> dict:
        """Serializes the ResultData into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.data_array:
            body["data_array"] = [v for v in self.data_array]
        if self.row_count is not None:
            body["row_count"] = self.row_count
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ResultData into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.data_array:
            body["data_array"] = self.data_array
        if self.row_count is not None:
            body["row_count"] = self.row_count
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ResultData:
        """Deserializes the ResultData from a dictionary."""
        return cls(data_array=d.get("data_array", None), row_count=d.get("row_count", None))


@dataclass
class ResultManifest:
    """Metadata describing the columns of a query result set."""

    column_count: Optional[int] = None
    """Number of columns in the result set."""

    columns: Optional[List[ColumnInfo]] = None
    """Information about each column in the result set."""

    facet_column_count: Optional[int] = None
    """Number of columns in the facet result."""

    facet_columns: Optional[List[ColumnInfo]] = None
    """Information about each facet column."""

    def as_dict(self) -> dict:
        """Serializes the ResultManifest into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.column_count is not None:
            body["column_count"] = self.column_count
        if self.columns:
            body["columns"] = [v.as_dict() for v in self.columns]
        if self.facet_column_count is not None:
            body["facet_column_count"] = self.facet_column_count
        if self.facet_columns:
            body["facet_columns"] = [v.as_dict() for v in self.facet_columns]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ResultManifest into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.column_count is not None:
            body["column_count"] = self.column_count
        if self.columns:
            body["columns"] = self.columns
        if self.facet_column_count is not None:
            body["facet_column_count"] = self.facet_column_count
        if self.facet_columns:
            body["facet_columns"] = self.facet_columns
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ResultManifest:
        """Deserializes the ResultManifest from a dictionary."""
        return cls(
            column_count=d.get("column_count", None),
            columns=_repeated_dict(d, "columns", ColumnInfo),
            facet_column_count=d.get("facet_column_count", None),
            facet_columns=_repeated_dict(d, "facet_columns", ColumnInfo),
        )


class ScalingChangeState(Enum):
    """State of the most recent scaling change request for a Standard endpoint."""

    SCALING_CHANGE_APPLIED = "SCALING_CHANGE_APPLIED"
    SCALING_CHANGE_IN_PROGRESS = "SCALING_CHANGE_IN_PROGRESS"
    SCALING_CHANGE_UNSPECIFIED = "SCALING_CHANGE_UNSPECIFIED"


@dataclass
class ScanIndexResponse:
    """Response for ScanIndex carrying a page of rows and an optional continuation token."""

    data: Optional[List[Dict[str, any]]] = None
    """Rows in this page, ordered by primary key. Each row is a JSON object that maps column names to
    values."""

    next_page_token: Optional[str] = None
    """Token for the next page; empty when the scan is exhausted."""

    def as_dict(self) -> dict:
        """Serializes the ScanIndexResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.data:
            body["data"] = [v for v in self.data]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ScanIndexResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.data:
            body["data"] = self.data
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ScanIndexResponse:
        """Deserializes the ScanIndexResponse from a dictionary."""
        return cls(data=d.get("data", None), next_page_token=d.get("next_page_token", None))


@dataclass
class SyncIndexResponse:
    """Response for SyncIndex. Empty today; reserved so future sync metadata (e.g. an operation handle)
    can be added without breaking the wire contract."""

    def as_dict(self) -> dict:
        """Serializes the SyncIndexResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SyncIndexResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SyncIndexResponse:
        """Deserializes the SyncIndexResponse from a dictionary."""
        return cls()


@dataclass
class TargetQpsIncreaseRecommendation:
    """A higher Target QPS for the endpoint's recent traffic, or a starting Target QPS when none is
    set. Field observations cover the evaluation window: the last 7 days, or since Target QPS last
    changed if that is later."""

    guidance_type: Optional[GuidanceType] = None
    """Guidance type this recommendation backs."""

    limit: Optional[TargetQpsIncreaseRecommendationLimit] = None
    """Why the suggestion is limited."""

    peak_demand_qps: Optional[float] = None
    """Highest hourly served plus capacity-rejected query rate in the evaluation window, in queries per
    second. For ``NEAR_TARGET_QPS``, the served query rate only."""

    peak_utilization_percent: Optional[float] = None
    """Highest hourly endpoint utilization percentage in the evaluation window."""

    rejected_query_count: Optional[int] = None
    """Capacity-rejected queries in the evaluation window."""

    suggested_target_qps: Optional[int] = None
    """Suggested Target QPS; unset for ``AT_MAX_TARGET_QPS`` and ``CAPACITY_LIMIT``."""

    def as_dict(self) -> dict:
        """Serializes the TargetQpsIncreaseRecommendation into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.guidance_type is not None:
            body["guidance_type"] = self.guidance_type.value
        if self.limit is not None:
            body["limit"] = self.limit.value
        if self.peak_demand_qps is not None:
            body["peak_demand_qps"] = self.peak_demand_qps
        if self.peak_utilization_percent is not None:
            body["peak_utilization_percent"] = self.peak_utilization_percent
        if self.rejected_query_count is not None:
            body["rejected_query_count"] = self.rejected_query_count
        if self.suggested_target_qps is not None:
            body["suggested_target_qps"] = self.suggested_target_qps
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TargetQpsIncreaseRecommendation into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.guidance_type is not None:
            body["guidance_type"] = self.guidance_type
        if self.limit is not None:
            body["limit"] = self.limit
        if self.peak_demand_qps is not None:
            body["peak_demand_qps"] = self.peak_demand_qps
        if self.peak_utilization_percent is not None:
            body["peak_utilization_percent"] = self.peak_utilization_percent
        if self.rejected_query_count is not None:
            body["rejected_query_count"] = self.rejected_query_count
        if self.suggested_target_qps is not None:
            body["suggested_target_qps"] = self.suggested_target_qps
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TargetQpsIncreaseRecommendation:
        """Deserializes the TargetQpsIncreaseRecommendation from a dictionary."""
        return cls(
            guidance_type=_enum(d, "guidance_type", GuidanceType),
            limit=_enum(d, "limit", TargetQpsIncreaseRecommendationLimit),
            peak_demand_qps=d.get("peak_demand_qps", None),
            peak_utilization_percent=d.get("peak_utilization_percent", None),
            rejected_query_count=_int64(d, "rejected_query_count"),
            suggested_target_qps=_int64(d, "suggested_target_qps"),
        )


class TargetQpsIncreaseRecommendationLimit(Enum):
    """Why the suggestion stops short of the traffic, or why there is none."""

    AT_MAX_TARGET_QPS = "AT_MAX_TARGET_QPS"
    CAPACITY_LIMIT = "CAPACITY_LIMIT"
    MAX_TARGET_QPS = "MAX_TARGET_QPS"
    STEP_LIMIT = "STEP_LIMIT"


@dataclass
class TargetQpsRecommendation:
    """A lower Target QPS that would still serve the endpoint's recent peak query traffic."""

    level: Optional[TargetQpsRecommendationRecommendationLevel] = None
    """Severity of this recommendation."""

    peak_qps: Optional[float] = None
    """Highest hourly query rate over the last 7 days, in queries per second."""

    peak_utilization_percent: Optional[float] = None
    """Highest hourly endpoint utilization percentage over the last 7 days."""

    suggested_target_qps: Optional[int] = None
    """Suggested Target QPS."""

    def as_dict(self) -> dict:
        """Serializes the TargetQpsRecommendation into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.level is not None:
            body["level"] = self.level.value
        if self.peak_qps is not None:
            body["peak_qps"] = self.peak_qps
        if self.peak_utilization_percent is not None:
            body["peak_utilization_percent"] = self.peak_utilization_percent
        if self.suggested_target_qps is not None:
            body["suggested_target_qps"] = self.suggested_target_qps
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TargetQpsRecommendation into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.level is not None:
            body["level"] = self.level
        if self.peak_qps is not None:
            body["peak_qps"] = self.peak_qps
        if self.peak_utilization_percent is not None:
            body["peak_utilization_percent"] = self.peak_utilization_percent
        if self.suggested_target_qps is not None:
            body["suggested_target_qps"] = self.suggested_target_qps
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TargetQpsRecommendation:
        """Deserializes the TargetQpsRecommendation from a dictionary."""
        return cls(
            level=_enum(d, "level", TargetQpsRecommendationRecommendationLevel),
            peak_qps=d.get("peak_qps", None),
            peak_utilization_percent=d.get("peak_utilization_percent", None),
            suggested_target_qps=_int64(d, "suggested_target_qps"),
        )


class TargetQpsRecommendationRecommendationLevel(Enum):
    """Severity of a Target QPS recommendation."""

    INFO = "INFO"
    WARNING = "WARNING"


class ThroughputChangeRequestState(Enum):
    """State of the most recent throughput change request issued against a Storage Optimized endpoint.
    Surfaced on ``EndpointThroughputInfo.change_request_state``."""

    CHANGE_ADJUSTED = "CHANGE_ADJUSTED"
    CHANGE_FAILED = "CHANGE_FAILED"
    CHANGE_IN_PROGRESS = "CHANGE_IN_PROGRESS"
    CHANGE_REACHED_MAXIMUM = "CHANGE_REACHED_MAXIMUM"
    CHANGE_REACHED_MINIMUM = "CHANGE_REACHED_MINIMUM"
    CHANGE_SUCCESS = "CHANGE_SUCCESS"


@dataclass
class UpsertDataResponse:
    """Response for UpsertData."""

    result: Optional[DataModificationResult] = None
    """Per-row outcome of the upsert."""

    status: Optional[DataModificationStatus] = None
    """Overall status of the upsert: ``SUCCESS`` when every row was written, ``PARTIAL_SUCCESS`` when
    some rows failed (see ``result.failed_primary_keys``), or ``FAILURE`` when the operation failed."""

    def as_dict(self) -> dict:
        """Serializes the UpsertDataResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.result:
            body["result"] = self.result.as_dict()
        if self.status is not None:
            body["status"] = self.status.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpsertDataResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.result:
            body["result"] = self.result
        if self.status is not None:
            body["status"] = self.status
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpsertDataResponse:
        """Deserializes the UpsertDataResponse from a dictionary."""
        return cls(
            result=_from_dict(d, "result", DataModificationResult), status=_enum(d, "status", DataModificationStatus)
        )


class WarningStatusCode(Enum):
    """Status code categorizing an advisory warning surfaced on an AI Search endpoint."""

    ENDPOINT_HAS_INDEX_WITHOUT_OPTIMIZED_ROUTE = "ENDPOINT_HAS_INDEX_WITHOUT_OPTIMIZED_ROUTE"
    ENDPOINT_HAS_MANAGED_INDEX = "ENDPOINT_HAS_MANAGED_INDEX"


class AiSearchAPI:
    """**AI Search Endpoint**: Represents the compute resources to host AI Search indexes. AIP-conformant
    replacement for the legacy VectorSearchEndpoints API; functionally equivalent."""

    def __init__(self, api_client):
        self._api = api_client

    def create_endpoint(self, parent: str, endpoint: Endpoint, *, endpoint_id: Optional[str] = None) -> Endpoint:
        """Create a new AI Search endpoint.

        :param parent: str
          The Workspace where this Endpoint will be created. Format: ``workspaces/{workspace_id}``
        :param endpoint: :class:`Endpoint`
          The Endpoint resource to create. Fields other than ``endpoint.name`` carry the desired
          configuration; ``endpoint.name`` is server-assigned from ``parent`` and ``endpoint_id``.
        :param endpoint_id: str (optional)
          Short name of the endpoint, which becomes the last segment of ``name``. The server rejects a request
          without it. The name can have at most 50 characters, can contain only lowercase letters, digits,
          hyphens, periods, and underscores, and must start and end with a letter or digit.

        :returns: :class:`Endpoint`
        """

        body = endpoint.as_dict()
        query = {}
        if endpoint_id is not None:
            query["endpoint_id"] = endpoint_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/ai-search/{parent}/endpoints", query=query, body=body, headers=headers)
        return Endpoint.from_dict(res)

    def create_index(self, parent: str, index: Index, *, index_id: Optional[str] = None) -> Index:
        """Create a new AI Search index. The index is provisioned asynchronously; ``status.ready`` on GetIndex
        reports when it can serve queries.

        :param parent: str
          The Endpoint where this Index will be created. Format:
          ``workspaces/{workspace_id}/endpoints/{endpoint_id}``
        :param index: :class:`Index`
          The Index resource to create. Fields other than ``index.name`` carry the desired configuration;
          ``index.name`` is server-assigned from ``parent`` and ``index_id``.
        :param index_id: str (optional)
          Three-level Unity Catalog table name for the new index, in the form ``catalog.schema.name``. The
          server composes the full ``Index.name`` as ``{parent}/indexes/{index_id}`` and rejects an empty
          value.

        :returns: :class:`Index`
        """

        body = index.as_dict()
        query = {}
        if index_id is not None:
            query["index_id"] = index_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/ai-search/{parent}/indexes", query=query, body=body, headers=headers)
        return Index.from_dict(res)

    def delete_endpoint(self, name: str):
        """Delete an AI Search endpoint.

        :param name: str
          Full resource name of the endpoint to delete. Format:
          ``workspaces/{workspace_id}/endpoints/{endpoint_id}``


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/ai-search/{name}", headers=headers)

    def delete_index(self, name: str):
        """Delete an AI Search index.

        :param name: str
          Full resource name of the index to delete. Format:
          ``workspaces/{workspace_id}/endpoints/{endpoint_id}/indexes/{index_id}``


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/ai-search/{name}", headers=headers)

    def get_endpoint(
        self,
        name: str,
        *,
        include_target_qps_recommendation: Optional[bool] = None,
        include_warnings: Optional[bool] = None,
    ) -> Endpoint:
        """Get details for a single AI Search endpoint.

        :param name: str
          Full resource name of the endpoint. Format: ``workspaces/{workspace_id}/endpoints/{endpoint_id}``
        :param include_target_qps_recommendation: bool (optional)
          Whether to add Target QPS recommendations (``guidance.target_qps_recommendation`` and
          ``guidance.target_qps_increase``) to the endpoint's guidance. Recommendations are computed only for
          some Standard endpoints.
        :param include_warnings: bool (optional)
          Whether to compute and return the endpoint's ``warnings``; see ``Endpoint.warnings`` for when they
          are returned. Defaults to false because computing warnings adds work to the request.

        :returns: :class:`Endpoint`
        """

        query = {}
        if include_target_qps_recommendation is not None:
            query["include_target_qps_recommendation"] = include_target_qps_recommendation
        if include_warnings is not None:
            query["include_warnings"] = include_warnings
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/ai-search/{name}", query=query, headers=headers)
        return Endpoint.from_dict(res)

    def get_index(self, name: str) -> Index:
        """Get details for a single AI Search index.

        :param name: str
          Full resource name of the index. Format:
          ``workspaces/{workspace_id}/endpoints/{endpoint_id}/indexes/{index_id}``

        :returns: :class:`Index`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/ai-search/{name}", headers=headers)
        return Index.from_dict(res)

    def list_endpoints(
        self, parent: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[Endpoint]:
        """List AI Search endpoints in a workspace.

        :param parent: str
          The Workspace that owns this collection of endpoints. Format: ``workspaces/{workspace_id}``
        :param page_size: int (optional)
          Maximum number of endpoints to return in one page. The server applies its own page size limit, so a
          page can hold fewer endpoints than ``page_size`` even when more remain.
        :param page_token: str (optional)
          Page token from a previous response. If not provided, returns the first page.

        :returns: Iterator over :class:`Endpoint`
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
            json = self._api.do("GET", f"/api/2.0/ai-search/{parent}/endpoints", query=query, headers=headers)
            if "endpoints" in json:
                for v in json["endpoints"]:
                    yield Endpoint.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_indexes(
        self, parent: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[Index]:
        """List AI Search indexes on an endpoint.

        :param parent: str
          The Endpoint that owns this collection of indexes. Format:
          ``workspaces/{workspace_id}/endpoints/{endpoint_id}``
        :param page_size: int (optional)
          Maximum number of indexes to return. When unset, every index on the endpoint is returned.
        :param page_token: str (optional)
          Page token from a previous response. If not provided, returns the first page.

        :returns: Iterator over :class:`Index`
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
            json = self._api.do("GET", f"/api/2.0/ai-search/{parent}/indexes", query=query, headers=headers)
            if "indexes" in json:
                for v in json["indexes"]:
                    yield Index.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def metrics_endpoint(
        self,
        name: str,
        start_time: Timestamp,
        metrics: List[EndpointMetric],
        *,
        end_time: Optional[Timestamp] = None,
        granularity: Optional[Duration] = None,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[EndpointMetricSeries]:
        """Read the metrics of an AI Search endpoint over a time range. A series for an index is returned only if
        the caller can access that index: series for indexes the caller cannot access or that no longer exist
        are omitted, and so can series for an index created in the last minute. Series whose ``index_name`` is
        ``UNKNOWN`` or empty are returned. The request fails if access cannot be determined. Series not split
        by ``index_name`` cover every index on the endpoint. Series are returned in pages, ordered by metric
        name, percentile and labels.

        :param name: str
          Full resource name of the endpoint. Format: ``workspaces/{workspace_id}/endpoints/{endpoint_id}``
        :param start_time: Timestamp
          Start of the time range, rounded down to the minute. Must be within the last 169 hours.
        :param metrics: List[:class:`EndpointMetric`]
          Metrics to read. Must not be empty. Each entry names a metric and optionally narrows it with labels
          or a percentile.
        :param end_time: Timestamp (optional)
          End of the time range, rounded down to the minute. Defaults to the current time. Must be later than
          ``start_time``.
        :param granularity: Duration (optional)
          Requested interval between data points, in whole seconds. Defaults to 60 seconds, which is also the
          minimum. The server may return a finer or coarser interval, such as one point per hour for peak
          metrics; read the interval from the returned points.
        :param page_size: int (optional)
          Maximum number of series to return in one page. Must not be negative. Defaults to 100; values above
          10000 are reduced to 10000.
        :param page_token: str (optional)
          Page token from a previous response. If not provided, returns the first page. All other request
          fields except ``page_size`` must match the request that returned the token. Later pages keep the end
          time of the first page, so a read without ``end_time`` covers one time range across pages.

        :returns: Iterator over :class:`EndpointMetricSeries`
        """

        body = {}
        if end_time is not None:
            body["end_time"] = end_time.ToJsonString()
        if granularity is not None:
            body["granularity"] = granularity.ToJsonString()
        if metrics is not None:
            body["metrics"] = [v.as_dict() for v in metrics]
        if page_size is not None:
            body["page_size"] = page_size
        if page_token is not None:
            body["page_token"] = page_token
        if start_time is not None:
            body["start_time"] = start_time.ToJsonString()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("POST", f"/api/2.0/ai-search/{name}/metrics", body=body, headers=headers)
            if "series" in json:
                for v in json["series"]:
                    yield EndpointMetricSeries.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            body["page_token"] = json["next_page_token"]

    def query_index(
        self,
        name: str,
        columns: List[str],
        *,
        columns_to_rerank: Optional[List[str]] = None,
        facets: Optional[List[str]] = None,
        filters_json: Optional[str] = None,
        max_results: Optional[int] = None,
        query_columns: Optional[List[str]] = None,
        query_text: Optional[str] = None,
        query_type: Optional[str] = None,
        query_vector: Optional[List[float]] = None,
        reranker: Optional[RerankerConfig] = None,
        score_threshold: Optional[float] = None,
        sort_columns: Optional[List[str]] = None,
    ) -> QueryIndexResponse:
        """Query (search) an AI Search index. Read-only, so a read-scoped token may invoke it.

        :param name: str
          Full resource name of the index to query. Format:
          ``workspaces/{workspace_id}/endpoints/{endpoint_id}/indexes/{index_id}``
        :param columns: List[str]
          Columns to include in each result row. Only columns that are part of the index can be returned.
        :param columns_to_rerank: List[str] (optional)
          Columns whose values are sent to the reranker.
        :param facets: List[str] (optional)
          Facets to compute over the matched results (e.g. ``"category TOP 5"``).
        :param filters_json: str (optional)
          JSON object of filters to apply, serialized as a string. Each key is a column name with an optional
          operator suffix such as ``<``, ``>=``, ``NOT``, or ``OR``, and each value is the value to compare
          against. Only columns that are part of the index can be filtered. See
          https://docs.databricks.com/aws/en/ai-search/query-ai-search#filters for the supported operators.
        :param max_results: int (optional)
          Maximum number of results to return. Defaults to 10. It corresponds to ``num_results`` in the Vector
          Search API.
        :param query_columns: List[str] (optional)
          Text columns to search for ``query_text``. When empty, all text columns are searched.
        :param query_text: str (optional)
          Query text. Required for Delta Sync indexes that compute embeddings from a model endpoint, and for
          ``HYBRID`` and ``FULL_TEXT`` queries.
        :param query_type: str (optional)
          Query type: ``ANN`` for vector similarity search, ``HYBRID`` for combined vector and keyword search,
          or ``FULL_TEXT`` for keyword search without embeddings. Defaults to ``ANN``.
        :param query_vector: List[float] (optional)
          Query vector. Required for Direct Access indexes and Delta Sync indexes with self-managed vectors.
        :param reranker: :class:`RerankerConfig` (optional)
          If set, results are reranked before being returned. See
          https://docs.databricks.com/aws/en/ai-search/query-ai-search#rerank for details.
        :param score_threshold: float (optional)
          Score threshold for the approximate nearest-neighbor search; results that score below it are not
          returned. Defaults to 0.0.
        :param sort_columns: List[str] (optional)
          Sort clauses, e.g. ``["rating DESC", "price ASC"]``. Overrides relevance ordering.

        :returns: :class:`QueryIndexResponse`
        """

        body = {}
        if columns is not None:
            body["columns"] = [v for v in columns]
        if columns_to_rerank is not None:
            body["columns_to_rerank"] = [v for v in columns_to_rerank]
        if facets is not None:
            body["facets"] = [v for v in facets]
        if filters_json is not None:
            body["filters_json"] = filters_json
        if max_results is not None:
            body["max_results"] = max_results
        if query_columns is not None:
            body["query_columns"] = [v for v in query_columns]
        if query_text is not None:
            body["query_text"] = query_text
        if query_type is not None:
            body["query_type"] = query_type
        if query_vector is not None:
            body["query_vector"] = [v for v in query_vector]
        if reranker is not None:
            body["reranker"] = reranker.as_dict()
        if score_threshold is not None:
            body["score_threshold"] = score_threshold
        if sort_columns is not None:
            body["sort_columns"] = [v for v in sort_columns]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/ai-search/{name}:query", body=body, headers=headers)
        return QueryIndexResponse.from_dict(res)

    def remove_data(self, name: str, primary_keys: List[str]) -> RemoveDataResponse:
        """Remove rows by primary key from a Direct Access AI Search index.

        :param name: str
          Full resource name of the index. Must be a Direct Access index. Format:
          ``workspaces/{workspace_id}/endpoints/{endpoint_id}/indexes/{index_id}``
        :param primary_keys: List[str]
          Primary keys of the rows to remove.

        :returns: :class:`RemoveDataResponse`
        """

        body = {}
        if primary_keys is not None:
            body["primary_keys"] = [v for v in primary_keys]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/ai-search/{name}:removeData", body=body, headers=headers)
        return RemoveDataResponse.from_dict(res)

    def scan_index(
        self, name: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> ScanIndexResponse:
        """Scan (paginate over) the rows of an AI Search index.

        :param name: str
          Full resource name of the index to scan. Format:
          ``workspaces/{workspace_id}/endpoints/{endpoint_id}/indexes/{index_id}``
        :param page_size: int (optional)
          Maximum number of rows to return in this page. Defaults to 10.
        :param page_token: str (optional)
          Page token from a previous response; if unset, scanning starts from the beginning.

        :returns: :class:`ScanIndexResponse`
        """

        body = {}
        if page_size is not None:
            body["page_size"] = page_size
        if page_token is not None:
            body["page_token"] = page_token
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/ai-search/{name}:scan", body=body, headers=headers)
        return ScanIndexResponse.from_dict(res)

    def sync_index(self, name: str) -> SyncIndexResponse:
        """Start a sync of a Delta Sync AI Search index with its source Delta table. Use it with ``TRIGGERED``
        pipelines; ``CONTINUOUS`` pipelines sync automatically. Direct Access indexes are written through
        UpsertData instead.

        :param name: str
          Full resource name of the index to synchronize. Must be a Delta Sync index. Format:
          ``workspaces/{workspace_id}/endpoints/{endpoint_id}/indexes/{index_id}``

        :returns: :class:`SyncIndexResponse`
        """

        body = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/ai-search/{name}:sync", body=body, headers=headers)
        return SyncIndexResponse.from_dict(res)

    def update_endpoint(self, name: str, endpoint: Endpoint, update_mask: FieldMask) -> Endpoint:
        """Update an existing AI Search endpoint. Only the fields named in ``update_mask`` change. The server
        applies a mask that spans several settings, such as ``budget_policy_id`` and ``custom_tags``, one
        setting at a time, so if a later setting fails, the earlier ones may already have been applied.

        :param name: str
          Full resource name of the endpoint, in the form
          ``workspaces/{workspace_id}/endpoints/{endpoint_id}``. On create, the server composes it from
          ``parent`` and ``endpoint_id`` and ignores any value supplied in the request body.
        :param endpoint: :class:`Endpoint`
          The Endpoint resource to update. ``endpoint.name`` carries the full resource path.
        :param update_mask: FieldMask
          Comma-separated list of ``Endpoint`` fields to update. The updatable fields are
          ``budget_policy_id``, ``usage_policy_id``, ``custom_tags``, ``replica_count``, and ``target_qps``.
          ``target_qps`` cannot be updated together with ``replica_count`` or with ``throughput_info`` that
          requests replicas. The server rejects nested paths and unknown fields.

        :returns: :class:`Endpoint`
        """

        body = endpoint.as_dict()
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

        res = self._api.do("PATCH", f"/api/2.0/ai-search/{name}", query=query, body=body, headers=headers)
        return Endpoint.from_dict(res)

    def upsert_data(self, name: str, inputs_json: str) -> UpsertDataResponse:
        """Upsert rows into a Direct Access AI Search index.

        :param name: str
          Full resource name of the index. Must be a Direct Access index. Format:
          ``workspaces/{workspace_id}/endpoints/{endpoint_id}/indexes/{index_id}``
        :param inputs_json: str
          JSON array of the rows to insert or update, serialized as a string. Each element is an object that
          maps column names to values and must include the primary key column; vector columns are given as
          arrays of numbers. A row whose primary key already exists is overwritten. The array must not be
          empty.

        :returns: :class:`UpsertDataResponse`
        """

        body = {}
        if inputs_json is not None:
            body["inputs_json"] = inputs_json
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/ai-search/{name}:upsertData", body=body, headers=headers)
        return UpsertDataResponse.from_dict(res)
