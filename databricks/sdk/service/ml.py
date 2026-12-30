# Code generated from OpenAPI specs by Databricks SDK Generator. DO NOT EDIT.
# ruff: noqa: F811, F841
# F401 is intentionally NOT covered: `make fmt` uses `ruff check --fix-only`
# to strip the fat-import header below; ignoring F401 would defeat that.

from __future__ import annotations
from dataclasses import dataclass
from datetime import timedelta
from enum import Enum
from typing import Dict, List, Any, Iterator, Callable, Optional

from google.protobuf.duration_pb2 import Duration
from google.protobuf.timestamp_pb2 import Timestamp

import time
import random
import logging
import uuid

from ..errors import OperationFailed
from databricks.sdk.service._internal import (
    _duration,
    _enum,
    _from_dict,
    _int64,
    _repeated_dict,
    _repeated_enum,
    _timestamp,
    Wait,
)
from databricks.sdk.common.types.fieldmask import FieldMask
from databricks.sdk.common import lro
from databricks.sdk.retries import RetryError, poll


_LOG = logging.getLogger("databricks.sdk")


# all definitions in this file are in alphabetical order


@dataclass
class Activity:
    """For activities, this contains the activity recorded for the action. For comments, this contains
    the comment details. For transition requests, this contains the transition request details."""

    activity_type: Optional[ActivityType] = None

    comment: Optional[str] = None
    """User-provided comment associated with the activity, comment, or transition request."""

    creation_timestamp: Optional[int] = None
    """Creation time of the object, as a Unix timestamp in milliseconds."""

    from_stage: Optional[str] = None
    """Source stage of the transition (if the activity is stage transition related). Valid values are:
    
    - ``None``: The initial stage of a model version.
    - ``Staging``: Staging or pre-production stage.
    - ``Production``: Production stage.
    - ``Archived``: Archived stage."""

    id: Optional[str] = None
    """Unique identifier for the object."""

    last_updated_timestamp: Optional[int] = None
    """Time of the object at last update, as a Unix timestamp in milliseconds."""

    system_comment: Optional[str] = None
    """Comment made by system, for example explaining an activity of type ``SYSTEM_TRANSITION``. It
    usually describes a side effect, such as a version being archived as part of another version's
    stage transition, and may not be returned for some activity types."""

    to_stage: Optional[str] = None
    """Target stage of the transition (if the activity is stage transition related). Valid values are:
    
    - ``None``: The initial stage of a model version.
    - ``Staging``: Staging or pre-production stage.
    - ``Production``: Production stage.
    - ``Archived``: Archived stage."""

    user_id: Optional[str] = None
    """The username of the user that created the object."""

    def as_dict(self) -> dict:
        """Serializes the Activity into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.activity_type is not None:
            body["activity_type"] = self.activity_type.value
        if self.comment is not None:
            body["comment"] = self.comment
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.from_stage is not None:
            body["from_stage"] = self.from_stage
        if self.id is not None:
            body["id"] = self.id
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.system_comment is not None:
            body["system_comment"] = self.system_comment
        if self.to_stage is not None:
            body["to_stage"] = self.to_stage
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Activity into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.activity_type is not None:
            body["activity_type"] = self.activity_type
        if self.comment is not None:
            body["comment"] = self.comment
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.from_stage is not None:
            body["from_stage"] = self.from_stage
        if self.id is not None:
            body["id"] = self.id
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.system_comment is not None:
            body["system_comment"] = self.system_comment
        if self.to_stage is not None:
            body["to_stage"] = self.to_stage
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Activity:
        """Deserializes the Activity from a dictionary."""
        return cls(
            activity_type=_enum(d, "activity_type", ActivityType),
            comment=d.get("comment", None),
            creation_timestamp=_int64(d, "creation_timestamp"),
            from_stage=d.get("from_stage", None),
            id=d.get("id", None),
            last_updated_timestamp=_int64(d, "last_updated_timestamp"),
            system_comment=d.get("system_comment", None),
            to_stage=d.get("to_stage", None),
            user_id=d.get("user_id", None),
        )


class ActivityAction(Enum):
    """An action that a user (with sufficient permissions) could take on an activity or comment.

    For activities, valid values are:

    - ``APPROVE_TRANSITION_REQUEST``: Approve a transition request
    - ``REJECT_TRANSITION_REQUEST``: Reject a transition request
    - ``CANCEL_TRANSITION_REQUEST``: Cancel (delete) a transition request

    For comments, valid values are:

    - ``EDIT_COMMENT``: Edit the comment
    - ``DELETE_COMMENT``: Delete the comment"""

    APPROVE_TRANSITION_REQUEST = "APPROVE_TRANSITION_REQUEST"
    CANCEL_TRANSITION_REQUEST = "CANCEL_TRANSITION_REQUEST"
    DELETE_COMMENT = "DELETE_COMMENT"
    EDIT_COMMENT = "EDIT_COMMENT"
    REJECT_TRANSITION_REQUEST = "REJECT_TRANSITION_REQUEST"


class ActivityType(Enum):
    """Type of activity. Valid values are:

    - ``APPLIED_TRANSITION``: User applied the corresponding stage transition.
    - ``REQUESTED_TRANSITION``: User requested the corresponding stage transition.
    - ``CANCELLED_REQUEST``: User cancelled an existing transition request.
    - ``APPROVED_REQUEST``: User approved the corresponding stage transition.
    - ``REJECTED_REQUEST``: User rejected the coressponding stage transition.
    - ``SYSTEM_TRANSITION``: For events performed as a side effect, such as archiving existing model
      versions in a stage."""

    APPLIED_TRANSITION = "APPLIED_TRANSITION"
    APPROVED_REQUEST = "APPROVED_REQUEST"
    CANCELLED_REQUEST = "CANCELLED_REQUEST"
    NEW_COMMENT = "NEW_COMMENT"
    REJECTED_REQUEST = "REJECTED_REQUEST"
    REQUESTED_TRANSITION = "REQUESTED_TRANSITION"
    SYSTEM_TRANSITION = "SYSTEM_TRANSITION"


@dataclass
class AggregationFunction:
    """An aggregation function applied over a time window."""

    approx_count_distinct: Optional[ApproxCountDistinctFunction] = None

    approx_percentile: Optional[ApproxPercentileFunction] = None

    avg: Optional[AvgFunction] = None

    count_function: Optional[CountFunction] = None

    first: Optional[FirstFunction] = None

    first_distinct: Optional[FirstDistinctFunction] = None

    first_n: Optional[FirstNFunction] = None

    last: Optional[LastFunction] = None

    last_distinct: Optional[LastDistinctFunction] = None

    last_n: Optional[LastNFunction] = None

    max: Optional[MaxFunction] = None

    min: Optional[MinFunction] = None

    stddev_pop: Optional[StddevPopFunction] = None

    stddev_samp: Optional[StddevSampFunction] = None

    sum: Optional[SumFunction] = None

    time_window: Optional[TimeWindow] = None
    """The time window over which the aggregation is computed."""

    var_pop: Optional[VarPopFunction] = None

    var_samp: Optional[VarSampFunction] = None

    def as_dict(self) -> dict:
        """Serializes the AggregationFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.approx_count_distinct:
            body["approx_count_distinct"] = self.approx_count_distinct.as_dict()
        if self.approx_percentile:
            body["approx_percentile"] = self.approx_percentile.as_dict()
        if self.avg:
            body["avg"] = self.avg.as_dict()
        if self.count_function:
            body["count_function"] = self.count_function.as_dict()
        if self.first:
            body["first"] = self.first.as_dict()
        if self.first_distinct:
            body["first_distinct"] = self.first_distinct.as_dict()
        if self.first_n:
            body["first_n"] = self.first_n.as_dict()
        if self.last:
            body["last"] = self.last.as_dict()
        if self.last_distinct:
            body["last_distinct"] = self.last_distinct.as_dict()
        if self.last_n:
            body["last_n"] = self.last_n.as_dict()
        if self.max:
            body["max"] = self.max.as_dict()
        if self.min:
            body["min"] = self.min.as_dict()
        if self.stddev_pop:
            body["stddev_pop"] = self.stddev_pop.as_dict()
        if self.stddev_samp:
            body["stddev_samp"] = self.stddev_samp.as_dict()
        if self.sum:
            body["sum"] = self.sum.as_dict()
        if self.time_window:
            body["time_window"] = self.time_window.as_dict()
        if self.var_pop:
            body["var_pop"] = self.var_pop.as_dict()
        if self.var_samp:
            body["var_samp"] = self.var_samp.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AggregationFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.approx_count_distinct:
            body["approx_count_distinct"] = self.approx_count_distinct
        if self.approx_percentile:
            body["approx_percentile"] = self.approx_percentile
        if self.avg:
            body["avg"] = self.avg
        if self.count_function:
            body["count_function"] = self.count_function
        if self.first:
            body["first"] = self.first
        if self.first_distinct:
            body["first_distinct"] = self.first_distinct
        if self.first_n:
            body["first_n"] = self.first_n
        if self.last:
            body["last"] = self.last
        if self.last_distinct:
            body["last_distinct"] = self.last_distinct
        if self.last_n:
            body["last_n"] = self.last_n
        if self.max:
            body["max"] = self.max
        if self.min:
            body["min"] = self.min
        if self.stddev_pop:
            body["stddev_pop"] = self.stddev_pop
        if self.stddev_samp:
            body["stddev_samp"] = self.stddev_samp
        if self.sum:
            body["sum"] = self.sum
        if self.time_window:
            body["time_window"] = self.time_window
        if self.var_pop:
            body["var_pop"] = self.var_pop
        if self.var_samp:
            body["var_samp"] = self.var_samp
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AggregationFunction:
        """Deserializes the AggregationFunction from a dictionary."""
        return cls(
            approx_count_distinct=_from_dict(d, "approx_count_distinct", ApproxCountDistinctFunction),
            approx_percentile=_from_dict(d, "approx_percentile", ApproxPercentileFunction),
            avg=_from_dict(d, "avg", AvgFunction),
            count_function=_from_dict(d, "count_function", CountFunction),
            first=_from_dict(d, "first", FirstFunction),
            first_distinct=_from_dict(d, "first_distinct", FirstDistinctFunction),
            first_n=_from_dict(d, "first_n", FirstNFunction),
            last=_from_dict(d, "last", LastFunction),
            last_distinct=_from_dict(d, "last_distinct", LastDistinctFunction),
            last_n=_from_dict(d, "last_n", LastNFunction),
            max=_from_dict(d, "max", MaxFunction),
            min=_from_dict(d, "min", MinFunction),
            stddev_pop=_from_dict(d, "stddev_pop", StddevPopFunction),
            stddev_samp=_from_dict(d, "stddev_samp", StddevSampFunction),
            sum=_from_dict(d, "sum", SumFunction),
            time_window=_from_dict(d, "time_window", TimeWindow),
            var_pop=_from_dict(d, "var_pop", VarPopFunction),
            var_samp=_from_dict(d, "var_samp", VarSampFunction),
        )


@dataclass
class ApproveTransitionRequestResponse:
    activity: Optional[Activity] = None
    """New activity generated as a result of this operation."""

    def as_dict(self) -> dict:
        """Serializes the ApproveTransitionRequestResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.activity:
            body["activity"] = self.activity.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ApproveTransitionRequestResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.activity:
            body["activity"] = self.activity
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ApproveTransitionRequestResponse:
        """Deserializes the ApproveTransitionRequestResponse from a dictionary."""
        return cls(activity=_from_dict(d, "activity", Activity))


@dataclass
class ApproxCountDistinctFunction:
    """Computes the approximate count of distinct values."""

    input: str
    """The input column from which the approximate count of distinct values is computed."""

    relative_error: Optional[float] = None
    """The error the user accepts, as a fraction of the count, between 0.02 (by default) and 0.3. This
    is one standard error of the estimate, the same meaning as Spark's relativeSD: 0.02 means the
    result is within ±2% of the true count about 68% of the time (one standard deviation covers 68%
    of the region). Feature Store picks the sketch size that gives this relative error. If neither
    relative_error nor relative_sd is set, 0.02 is default chosen at feature creation."""

    relative_sd: Optional[float] = None
    """The maximum relative standard deviation allowed (default defined by Spark). Deprecated: use
    relative_error. When relative_error is set, reads return the same value here for clients that
    don't have relative_error, and a request may only send that value."""

    def as_dict(self) -> dict:
        """Serializes the ApproxCountDistinctFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        if self.relative_error is not None:
            body["relative_error"] = self.relative_error
        if self.relative_sd is not None:
            body["relative_sd"] = self.relative_sd
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ApproxCountDistinctFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        if self.relative_error is not None:
            body["relative_error"] = self.relative_error
        if self.relative_sd is not None:
            body["relative_sd"] = self.relative_sd
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ApproxCountDistinctFunction:
        """Deserializes the ApproxCountDistinctFunction from a dictionary."""
        return cls(
            input=d.get("input", None),
            relative_error=d.get("relative_error", None),
            relative_sd=d.get("relative_sd", None),
        )


@dataclass
class ApproxPercentileFunction:
    """Computes the approximate percentile of values."""

    input: str
    """The input column from which the approximate percentile is computed."""

    percentile: float
    """The percentile value to compute (between 0 and 1)."""

    accuracy: Optional[int] = None
    """The accuracy parameter (higher is more accurate but slower). Deprecated: use relative_error.
    When relative_error is set, reads return ceil(1 / relative_error) here for clients that don't
    have relative_error, and a request may only send that value."""

    relative_error: Optional[float] = None
    """The error the user accepts, as a fraction of rank, between 0.01 (by default) and 0.3. The result
    is within this rank error with 99% confidence: at 0.01, the value returned for p95 is between
    the true p94 and p96 at least 99% of the time. Feature Store picks the sketch size that gives
    this error. If neither relative_error nor accuracy is set, 0.01 is default chosen at feature
    creation."""

    def as_dict(self) -> dict:
        """Serializes the ApproxPercentileFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.accuracy is not None:
            body["accuracy"] = self.accuracy
        if self.input is not None:
            body["input"] = self.input
        if self.percentile is not None:
            body["percentile"] = self.percentile
        if self.relative_error is not None:
            body["relative_error"] = self.relative_error
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ApproxPercentileFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.accuracy is not None:
            body["accuracy"] = self.accuracy
        if self.input is not None:
            body["input"] = self.input
        if self.percentile is not None:
            body["percentile"] = self.percentile
        if self.relative_error is not None:
            body["relative_error"] = self.relative_error
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ApproxPercentileFunction:
        """Deserializes the ApproxPercentileFunction from a dictionary."""
        return cls(
            accuracy=_int64(d, "accuracy"),
            input=d.get("input", None),
            percentile=d.get("percentile", None),
            relative_error=d.get("relative_error", None),
        )


@dataclass
class AuthConfig:
    mtls_config: Optional[MtlsConfig] = None
    """Mutual-TLS authentication. See MtlsConfig."""

    uc_service_credential_name: Optional[str] = None
    """Name of the Unity Catalog service credential. This value will be set under the option
    databricks.serviceCredential"""

    def as_dict(self) -> dict:
        """Serializes the AuthConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.mtls_config:
            body["mtls_config"] = self.mtls_config.as_dict()
        if self.uc_service_credential_name is not None:
            body["uc_service_credential_name"] = self.uc_service_credential_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AuthConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.mtls_config:
            body["mtls_config"] = self.mtls_config
        if self.uc_service_credential_name is not None:
            body["uc_service_credential_name"] = self.uc_service_credential_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AuthConfig:
        """Deserializes the AuthConfig from a dictionary."""
        return cls(
            mtls_config=_from_dict(d, "mtls_config", MtlsConfig),
            uc_service_credential_name=d.get("uc_service_credential_name", None),
        )


@dataclass
class AvgFunction:
    """Computes the average of values."""

    input: str
    """The input column from which the average is computed. For Kafka sources, use dot-prefixed path
    notation (e.g., "value.amount"). For nested fields, the leaf node name is used. Colon-prefixed
    notation (e.g., "value:amount") is supported for backwards compatibility but is deprecated;
    migrate to dot notation."""

    def as_dict(self) -> dict:
        """Serializes the AvgFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AvgFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AvgFunction:
        """Deserializes the AvgFunction from a dictionary."""
        return cls(input=d.get("input", None))


@dataclass
class BackfillDateRangeStatus:
    """Backfill state of a range of output dates."""

    date_range: Optional[BackfillRange] = None
    """Output dates, not source data. Unlike in a request, an unset start or end means that side is
    unbounded."""

    phase: Optional[BackfillOperationMetadataPhase] = None
    """For PENDING, RUNNING and CANCELLED ranges, the earliest phase that still has pending work; for
    FAILED, the phase it failed in. Unset for SUCCEEDED."""

    state: Optional[BackfillOperationMetadataState] = None
    """Backfill state of these dates: PENDING (queued, not started yet), RUNNING (a chunk covering
    these dates has started, and their offline write isn't done yet), SUCCEEDED, FAILED or
    CANCELLED."""

    def as_dict(self) -> dict:
        """Serializes the BackfillDateRangeStatus into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.date_range:
            body["date_range"] = self.date_range.as_dict()
        if self.phase is not None:
            body["phase"] = self.phase.value
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the BackfillDateRangeStatus into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.date_range:
            body["date_range"] = self.date_range
        if self.phase is not None:
            body["phase"] = self.phase
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> BackfillDateRangeStatus:
        """Deserializes the BackfillDateRangeStatus from a dictionary."""
        return cls(
            date_range=_from_dict(d, "date_range", BackfillRange),
            phase=_enum(d, "phase", BackfillOperationMetadataPhase),
            state=_enum(d, "state", BackfillOperationMetadataState),
        )


@dataclass
class BackfillFeaturesResponse:
    """Result of a completed backfill."""

    def as_dict(self) -> dict:
        """Serializes the BackfillFeaturesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the BackfillFeaturesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> BackfillFeaturesResponse:
        """Deserializes the BackfillFeaturesResponse from a dictionary."""
        return cls()


@dataclass
class BackfillOperationMetadata:
    """Progress and configuration for a backfill."""

    backfill_ranges: Optional[List[BackfillRange]] = None
    """The requested time ranges, each aligned outward to the boundaries at which the features emit
    values. Ranges that overlap after alignment are combined into one. The backfill stops at the
    most recent materialized values, so a range may extend past the values that it recomputed. With
    range_mode OUTPUT_RANGE, these are ranges of feature value times instead of source data."""

    estimated_end_time: Optional[Timestamp] = None
    """Estimated completion time of offline feature computation. Unset before any progress is made,
    after offline computation finishes, once the backfill ends, or when feature_statuses is empty or
    the total amount of work is unknown."""

    feature_full_names: Optional[List[str]] = None
    """Full names of the features targeted by the backfill."""

    feature_statuses: Optional[List[FeatureBackfillStatus]] = None
    """One entry per requested feature (feature_full_names). Empty when no requested feature has
    offline output (e.g. a column-selection-only backfill)."""

    last_progress_time: Optional[Timestamp] = None
    """When the backfill last recorded progress. Unset before the first progress report or when
    feature_statuses is empty."""

    offline_rows_written: Optional[int] = None
    """Rows written to offline tables so far, summed over all offline table writes. Unset until an
    offline write succeeds or when feature_statuses is empty."""

    percent_complete: Optional[float] = None
    """Overall completion percentage across all features, from 0 to 100: 0 before it starts, 100 once
    SUCCEEDED, and the share finished once FAILED or CANCELLED. Unset when feature_statuses is empty
    or the total amount of work is unknown."""

    phase: Optional[BackfillOperationMetadataPhase] = None
    """The phase the backfill is in now. Unset when the backfill isn't running or when feature_statuses
    is empty."""

    range_mode: Optional[BackfillRangeMode] = None
    """How backfill_ranges are read."""

    state: Optional[BackfillOperationMetadataState] = None
    """Current state of the backfill."""

    def as_dict(self) -> dict:
        """Serializes the BackfillOperationMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.backfill_ranges:
            body["backfill_ranges"] = [v.as_dict() for v in self.backfill_ranges]
        if self.estimated_end_time is not None:
            body["estimated_end_time"] = self.estimated_end_time.ToJsonString()
        if self.feature_full_names:
            body["feature_full_names"] = [v for v in self.feature_full_names]
        if self.feature_statuses:
            body["feature_statuses"] = [v.as_dict() for v in self.feature_statuses]
        if self.last_progress_time is not None:
            body["last_progress_time"] = self.last_progress_time.ToJsonString()
        if self.offline_rows_written is not None:
            body["offline_rows_written"] = self.offline_rows_written
        if self.percent_complete is not None:
            body["percent_complete"] = self.percent_complete
        if self.phase is not None:
            body["phase"] = self.phase.value
        if self.range_mode is not None:
            body["range_mode"] = self.range_mode.value
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the BackfillOperationMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.backfill_ranges:
            body["backfill_ranges"] = self.backfill_ranges
        if self.estimated_end_time is not None:
            body["estimated_end_time"] = self.estimated_end_time
        if self.feature_full_names:
            body["feature_full_names"] = self.feature_full_names
        if self.feature_statuses:
            body["feature_statuses"] = self.feature_statuses
        if self.last_progress_time is not None:
            body["last_progress_time"] = self.last_progress_time
        if self.offline_rows_written is not None:
            body["offline_rows_written"] = self.offline_rows_written
        if self.percent_complete is not None:
            body["percent_complete"] = self.percent_complete
        if self.phase is not None:
            body["phase"] = self.phase
        if self.range_mode is not None:
            body["range_mode"] = self.range_mode
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> BackfillOperationMetadata:
        """Deserializes the BackfillOperationMetadata from a dictionary."""
        return cls(
            backfill_ranges=_repeated_dict(d, "backfill_ranges", BackfillRange),
            estimated_end_time=_timestamp(d, "estimated_end_time"),
            feature_full_names=d.get("feature_full_names", None),
            feature_statuses=_repeated_dict(d, "feature_statuses", FeatureBackfillStatus),
            last_progress_time=_timestamp(d, "last_progress_time"),
            offline_rows_written=_int64(d, "offline_rows_written"),
            percent_complete=d.get("percent_complete", None),
            phase=_enum(d, "phase", BackfillOperationMetadataPhase),
            range_mode=_enum(d, "range_mode", BackfillRangeMode),
            state=_enum(d, "state", BackfillOperationMetadataState),
        )


class BackfillOperationMetadataPhase(Enum):
    """Execution phase of a backfill."""

    PUBLISHING_ONLINE = "PUBLISHING_ONLINE"
    REFRESHING_UPSTREAM = "REFRESHING_UPSTREAM"
    WRITING_OFFLINE = "WRITING_OFFLINE"


class BackfillOperationMetadataState(Enum):
    """Lifecycle state of a backfill."""

    CANCELLED = "CANCELLED"
    FAILED = "FAILED"
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SUCCEEDED = "SUCCEEDED"


@dataclass
class BackfillRange:
    """A time range for a backfill. The range is aligned outward to the boundaries at which the feature
    emits values: every slide_duration for a sliding window or every window_duration for a tumbling
    window, shifted by offset. By default it is a range of source data, and feature values up to one
    window_duration after the aligned end may change. With BackfillFeaturesRequest.range_mode
    OUTPUT_RANGE, it is a range of feature value times instead, and only the values inside it
    change. The backfill stops at the most recent materialized values and leaves later values to
    materialization."""

    end_time: Optional[Timestamp] = None
    """End of the backfill range, exclusive. If unset, defaults to the most recent materialized values."""

    start_time: Optional[Timestamp] = None
    """Start of the backfill range, inclusive. If unset, defaults to the earliest source timestamp of
    the feature."""

    def as_dict(self) -> dict:
        """Serializes the BackfillRange into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.end_time is not None:
            body["end_time"] = self.end_time.ToJsonString()
        if self.start_time is not None:
            body["start_time"] = self.start_time.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the BackfillRange into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.end_time is not None:
            body["end_time"] = self.end_time
        if self.start_time is not None:
            body["start_time"] = self.start_time
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> BackfillRange:
        """Deserializes the BackfillRange from a dictionary."""
        return cls(end_time=_timestamp(d, "end_time"), start_time=_timestamp(d, "start_time"))


class BackfillRangeMode(Enum):
    """How a backfill reads its requested time ranges."""

    OUTPUT_RANGE = "OUTPUT_RANGE"
    SOURCE_RANGE = "SOURCE_RANGE"


@dataclass
class BackfillSource:
    delta_table_name: Optional[str] = None
    """The full three-part name (catalog, schema, name) of the Delta table containing the historical
    data to backfill."""

    delta_table_source: Optional[DeltaTableSource] = None
    """Deprecated: Use delta_table_name instead. Kept for backwards compatibility. The Delta table
    source containing the historical data to backfill. Only the delta table name is used for
    backfill, other fields are ignored."""

    def as_dict(self) -> dict:
        """Serializes the BackfillSource into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.delta_table_name is not None:
            body["delta_table_name"] = self.delta_table_name
        if self.delta_table_source:
            body["delta_table_source"] = self.delta_table_source.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the BackfillSource into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.delta_table_name is not None:
            body["delta_table_name"] = self.delta_table_name
        if self.delta_table_source:
            body["delta_table_source"] = self.delta_table_source
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> BackfillSource:
        """Deserializes the BackfillSource from a dictionary."""
        return cls(
            delta_table_name=d.get("delta_table_name", None),
            delta_table_source=_from_dict(d, "delta_table_source", DeltaTableSource),
        )


@dataclass
class BatchCreateMaterializedFeaturesResponse:
    materialized_features: Optional[List[MaterializedFeature]] = None
    """The created materialized features with assigned IDs."""

    def as_dict(self) -> dict:
        """Serializes the BatchCreateMaterializedFeaturesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.materialized_features:
            body["materialized_features"] = [v.as_dict() for v in self.materialized_features]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the BatchCreateMaterializedFeaturesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.materialized_features:
            body["materialized_features"] = self.materialized_features
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> BatchCreateMaterializedFeaturesResponse:
        """Deserializes the BatchCreateMaterializedFeaturesResponse from a dictionary."""
        return cls(materialized_features=_repeated_dict(d, "materialized_features", MaterializedFeature))


@dataclass
class CancelIssueDetectionRunResponse:
    """The issue detection run after the cancellation request. A run that had already ended is returned
    unchanged."""

    issue_detection_run: Optional[IssueDetectionRun] = None
    """The run, which reaches CANCELED once its agent's session ends, unless it had already ended."""

    def as_dict(self) -> dict:
        """Serializes the CancelIssueDetectionRunResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.issue_detection_run:
            body["issue_detection_run"] = self.issue_detection_run.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CancelIssueDetectionRunResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.issue_detection_run:
            body["issue_detection_run"] = self.issue_detection_run
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CancelIssueDetectionRunResponse:
        """Deserializes the CancelIssueDetectionRunResponse from a dictionary."""
        return cls(issue_detection_run=_from_dict(d, "issue_detection_run", IssueDetectionRun))


@dataclass
class ColumnIdentifier:
    variant_expr_path: str
    """String representation of the column name using dot-prefixed path notation."""

    def as_dict(self) -> dict:
        """Serializes the ColumnIdentifier into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.variant_expr_path is not None:
            body["variant_expr_path"] = self.variant_expr_path
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ColumnIdentifier into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.variant_expr_path is not None:
            body["variant_expr_path"] = self.variant_expr_path
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ColumnIdentifier:
        """Deserializes the ColumnIdentifier from a dictionary."""
        return cls(variant_expr_path=d.get("variant_expr_path", None))


@dataclass
class ColumnSelection:
    """A ColumnSelection function, equivalent to the LAST() record of an entity over a lifetime window"""

    column: str
    """Column name from source to select as the feature value."""

    def as_dict(self) -> dict:
        """Serializes the ColumnSelection into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.column is not None:
            body["column"] = self.column
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ColumnSelection into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.column is not None:
            body["column"] = self.column
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ColumnSelection:
        """Deserializes the ColumnSelection from a dictionary."""
        return cls(column=d.get("column", None))


class CommentActivityAction(Enum):
    """An action that a user (with sufficient permissions) could take on an activity or comment.

    For activities, valid values are:

    - ``APPROVE_TRANSITION_REQUEST``: Approve a transition request
    - ``REJECT_TRANSITION_REQUEST``: Reject a transition request
    - ``CANCEL_TRANSITION_REQUEST``: Cancel (delete) a transition request

    For comments, valid values are:

    - ``EDIT_COMMENT``: Edit the comment
    - ``DELETE_COMMENT``: Delete the comment"""

    APPROVE_TRANSITION_REQUEST = "APPROVE_TRANSITION_REQUEST"
    CANCEL_TRANSITION_REQUEST = "CANCEL_TRANSITION_REQUEST"
    DELETE_COMMENT = "DELETE_COMMENT"
    EDIT_COMMENT = "EDIT_COMMENT"
    REJECT_TRANSITION_REQUEST = "REJECT_TRANSITION_REQUEST"


@dataclass
class CommentObject:
    """For activities, this contains the activity recorded for the action. For comments, this contains
    the comment details. For transition requests, this contains the transition request details."""

    available_actions: Optional[List[CommentActivityAction]] = None
    """Array of actions on the activity allowed for the current viewer."""

    comment: Optional[str] = None
    """User-provided comment associated with the activity, comment, or transition request."""

    creation_timestamp: Optional[int] = None
    """Creation time of the object, as a Unix timestamp in milliseconds."""

    id: Optional[str] = None
    """Unique identifier for the object."""

    last_updated_timestamp: Optional[int] = None
    """Time of the object at last update, as a Unix timestamp in milliseconds."""

    user_id: Optional[str] = None
    """The username of the user that created the object."""

    def as_dict(self) -> dict:
        """Serializes the CommentObject into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.available_actions:
            body["available_actions"] = [v.value for v in self.available_actions]
        if self.comment is not None:
            body["comment"] = self.comment
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.id is not None:
            body["id"] = self.id
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CommentObject into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.available_actions:
            body["available_actions"] = self.available_actions
        if self.comment is not None:
            body["comment"] = self.comment
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.id is not None:
            body["id"] = self.id
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CommentObject:
        """Deserializes the CommentObject from a dictionary."""
        return cls(
            available_actions=_repeated_enum(d, "available_actions", CommentActivityAction),
            comment=d.get("comment", None),
            creation_timestamp=_int64(d, "creation_timestamp"),
            id=d.get("id", None),
            last_updated_timestamp=_int64(d, "last_updated_timestamp"),
            user_id=d.get("user_id", None),
        )


@dataclass
class ContinuousWindow:
    window_duration: str
    """The duration of the continuous window (must be positive)."""

    offset: Optional[str] = None
    """The offset of the continuous window (must be non-positive)."""

    def as_dict(self) -> dict:
        """Serializes the ContinuousWindow into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.offset is not None:
            body["offset"] = self.offset
        if self.window_duration is not None:
            body["window_duration"] = self.window_duration
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ContinuousWindow into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.offset is not None:
            body["offset"] = self.offset
        if self.window_duration is not None:
            body["window_duration"] = self.window_duration
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ContinuousWindow:
        """Deserializes the ContinuousWindow from a dictionary."""
        return cls(offset=d.get("offset", None), window_duration=d.get("window_duration", None))


@dataclass
class CountFunction:
    """Computes the count of values."""

    input: str
    """The input column from which the count is computed. For Kafka sources, use dot-prefixed path
    notation (e.g., "value.amount"). For nested fields, the leaf node name is used. Colon-prefixed
    notation (e.g., "value:amount") is supported for backwards compatibility but is deprecated;
    migrate to dot notation."""

    def as_dict(self) -> dict:
        """Serializes the CountFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CountFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CountFunction:
        """Deserializes the CountFunction from a dictionary."""
        return cls(input=d.get("input", None))


@dataclass
class CreateCommentResponse:
    comment: Optional[CommentObject] = None
    """New comment object"""

    def as_dict(self) -> dict:
        """Serializes the CreateCommentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.comment:
            body["comment"] = self.comment.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateCommentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.comment:
            body["comment"] = self.comment
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateCommentResponse:
        """Deserializes the CreateCommentResponse from a dictionary."""
        return cls(comment=_from_dict(d, "comment", CommentObject))


@dataclass
class CreateExperimentResponse:
    experiment_id: Optional[str] = None
    """Unique identifier for the experiment."""

    def as_dict(self) -> dict:
        """Serializes the CreateExperimentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.experiment_id is not None:
            body["experiment_id"] = self.experiment_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateExperimentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.experiment_id is not None:
            body["experiment_id"] = self.experiment_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateExperimentResponse:
        """Deserializes the CreateExperimentResponse from a dictionary."""
        return cls(experiment_id=d.get("experiment_id", None))


@dataclass
class CreateForecastingExperimentResponse:
    experiment_id: Optional[str] = None
    """The unique ID of the created forecasting experiment"""

    def as_dict(self) -> dict:
        """Serializes the CreateForecastingExperimentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.experiment_id is not None:
            body["experiment_id"] = self.experiment_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateForecastingExperimentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.experiment_id is not None:
            body["experiment_id"] = self.experiment_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateForecastingExperimentResponse:
        """Deserializes the CreateForecastingExperimentResponse from a dictionary."""
        return cls(experiment_id=d.get("experiment_id", None))


@dataclass
class CreateLoggedModelResponse:
    model: Optional[LoggedModel] = None
    """The newly created logged model."""

    def as_dict(self) -> dict:
        """Serializes the CreateLoggedModelResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model:
            body["model"] = self.model.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateLoggedModelResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model:
            body["model"] = self.model
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateLoggedModelResponse:
        """Deserializes the CreateLoggedModelResponse from a dictionary."""
        return cls(model=_from_dict(d, "model", LoggedModel))


@dataclass
class CreateMaterializedFeatureRequest:
    materialized_feature: MaterializedFeature
    """The materialized feature to create."""

    def as_dict(self) -> dict:
        """Serializes the CreateMaterializedFeatureRequest into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.materialized_feature:
            body["materialized_feature"] = self.materialized_feature.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateMaterializedFeatureRequest into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.materialized_feature:
            body["materialized_feature"] = self.materialized_feature
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateMaterializedFeatureRequest:
        """Deserializes the CreateMaterializedFeatureRequest from a dictionary."""
        return cls(materialized_feature=_from_dict(d, "materialized_feature", MaterializedFeature))


@dataclass
class CreateModelResponse:
    registered_model: Optional[Model] = None

    def as_dict(self) -> dict:
        """Serializes the CreateModelResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.registered_model:
            body["registered_model"] = self.registered_model.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateModelResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.registered_model:
            body["registered_model"] = self.registered_model
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateModelResponse:
        """Deserializes the CreateModelResponse from a dictionary."""
        return cls(registered_model=_from_dict(d, "registered_model", Model))


@dataclass
class CreateModelVersionResponse:
    model_version: Optional[ModelVersion] = None
    """The new model version, including the version number that the registry assigned."""

    def as_dict(self) -> dict:
        """Serializes the CreateModelVersionResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model_version:
            body["model_version"] = self.model_version.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateModelVersionResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model_version:
            body["model_version"] = self.model_version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateModelVersionResponse:
        """Deserializes the CreateModelVersionResponse from a dictionary."""
        return cls(model_version=_from_dict(d, "model_version", ModelVersion))


@dataclass
class CreateRunResponse:
    run: Optional[Run] = None
    """The newly created run."""

    def as_dict(self) -> dict:
        """Serializes the CreateRunResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.run:
            body["run"] = self.run.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateRunResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.run:
            body["run"] = self.run
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateRunResponse:
        """Deserializes the CreateRunResponse from a dictionary."""
        return cls(run=_from_dict(d, "run", Run))


@dataclass
class CreateTransitionRequestResponse:
    request: Optional[TransitionRequest] = None
    """New activity generated for stage transition request."""

    def as_dict(self) -> dict:
        """Serializes the CreateTransitionRequestResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.request:
            body["request"] = self.request.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateTransitionRequestResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.request:
            body["request"] = self.request
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateTransitionRequestResponse:
        """Deserializes the CreateTransitionRequestResponse from a dictionary."""
        return cls(request=_from_dict(d, "request", TransitionRequest))


@dataclass
class CreateWebhookResponse:
    webhook: Optional[RegistryWebhook] = None

    def as_dict(self) -> dict:
        """Serializes the CreateWebhookResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.webhook:
            body["webhook"] = self.webhook.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateWebhookResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.webhook:
            body["webhook"] = self.webhook
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateWebhookResponse:
        """Deserializes the CreateWebhookResponse from a dictionary."""
        return cls(webhook=_from_dict(d, "webhook", RegistryWebhook))


@dataclass
class CronSchedule:
    """A cron-based schedule trigger for batch materialization."""

    cron_expression: Optional[str] = None
    """The cron expression defining the schedule (e.g., "0 0 * * *" for daily at midnight). The
    schedule is interpreted in timezone_id (defaults to UTC). Required when mode is MANUAL (or
    unset). Left empty when mode is DERIVED, where the service computes it (aligned to UTC) from the
    features' window timing and fills it in on the response."""

    mode: Optional[CronScheduleMode] = None
    """How the schedule is determined. Defaults to MANUAL when unset."""

    paused: Optional[bool] = None
    """Whether automatic materialization is paused. Defaults to ``false``. Supported only for
    materializations in a materialization set. Use the ``UpdateMaterializationSet`` API to pause or
    resume the set.
    
    Pausing does not cancel running or queued runs. Runs can still be triggered through the
    ``TriggerMaterializationSet`` API. Resuming does not submit a run. Creating a paused
    materialization skips its initial run."""

    timezone_id: Optional[str] = None
    """A Java timezone ID. The schedule is resolved with respect to this timezone. Defaults to UTC when
    omitted. Can only be configured for MANUAL schedules; DERIVED schedules are always aligned to
    UTC."""

    def as_dict(self) -> dict:
        """Serializes the CronSchedule into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.cron_expression is not None:
            body["cron_expression"] = self.cron_expression
        if self.mode is not None:
            body["mode"] = self.mode.value
        if self.paused is not None:
            body["paused"] = self.paused
        if self.timezone_id is not None:
            body["timezone_id"] = self.timezone_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CronSchedule into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.cron_expression is not None:
            body["cron_expression"] = self.cron_expression
        if self.mode is not None:
            body["mode"] = self.mode
        if self.paused is not None:
            body["paused"] = self.paused
        if self.timezone_id is not None:
            body["timezone_id"] = self.timezone_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CronSchedule:
        """Deserializes the CronSchedule from a dictionary."""
        return cls(
            cron_expression=d.get("cron_expression", None),
            mode=_enum(d, "mode", CronScheduleMode),
            paused=d.get("paused", None),
            timezone_id=d.get("timezone_id", None),
        )


class CronScheduleMode(Enum):
    """The way a materialization schedule is arrived at."""

    DERIVED = "DERIVED"
    MANUAL = "MANUAL"


@dataclass
class CustomUdf:
    """A CustomUdf function applies a registered Unity Catalog function row-wise to source columns,
    producing a single output column per row."""

    function_path: str
    """Fully qualified 3-part Unity Catalog path of the function to apply."""

    input_bindings: Optional[List[InputBinding]] = None
    """Binds each UC function parameter to a source column. May be empty for zero-argument functions
    (e.g. a timestamp generator)."""

    def as_dict(self) -> dict:
        """Serializes the CustomUdf into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.function_path is not None:
            body["function_path"] = self.function_path
        if self.input_bindings:
            body["input_bindings"] = [v.as_dict() for v in self.input_bindings]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CustomUdf into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.function_path is not None:
            body["function_path"] = self.function_path
        if self.input_bindings:
            body["input_bindings"] = self.input_bindings
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CustomUdf:
        """Deserializes the CustomUdf from a dictionary."""
        return cls(
            function_path=d.get("function_path", None), input_bindings=_repeated_dict(d, "input_bindings", InputBinding)
        )


@dataclass
class DataSource:
    """Specifies the data source backing a feature. Exactly one source type must be set."""

    delta_table_source: Optional[DeltaTableSource] = None
    """A Delta table data source."""

    feature_view_source: Optional[FeatureViewSource] = None
    """A data source composed from registered upstream Features."""

    iceberg_table_source: Optional[IcebergTableSource] = None
    """A Unity Catalog managed or foreign Iceberg table source."""

    kafka_source: Optional[KafkaSource] = None
    """A Kafka stream data source."""

    lateness: Optional[SourceLateness] = None
    """Completeness timing for this Feature's use of the source. This configuration is part of the
    Feature definition; it does not modify the underlying table or stream."""

    request_source: Optional[RequestSource] = None
    """A request-time data source."""

    sdp_source: Optional[SdpSource] = None
    """A Spark Declarative Pipeline data source."""

    stream_source: Optional[StreamSource] = None
    """A Stream data source."""

    def as_dict(self) -> dict:
        """Serializes the DataSource into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.delta_table_source:
            body["delta_table_source"] = self.delta_table_source.as_dict()
        if self.feature_view_source:
            body["feature_view_source"] = self.feature_view_source.as_dict()
        if self.iceberg_table_source:
            body["iceberg_table_source"] = self.iceberg_table_source.as_dict()
        if self.kafka_source:
            body["kafka_source"] = self.kafka_source.as_dict()
        if self.lateness:
            body["lateness"] = self.lateness.as_dict()
        if self.request_source:
            body["request_source"] = self.request_source.as_dict()
        if self.sdp_source:
            body["sdp_source"] = self.sdp_source.as_dict()
        if self.stream_source:
            body["stream_source"] = self.stream_source.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DataSource into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.delta_table_source:
            body["delta_table_source"] = self.delta_table_source
        if self.feature_view_source:
            body["feature_view_source"] = self.feature_view_source
        if self.iceberg_table_source:
            body["iceberg_table_source"] = self.iceberg_table_source
        if self.kafka_source:
            body["kafka_source"] = self.kafka_source
        if self.lateness:
            body["lateness"] = self.lateness
        if self.request_source:
            body["request_source"] = self.request_source
        if self.sdp_source:
            body["sdp_source"] = self.sdp_source
        if self.stream_source:
            body["stream_source"] = self.stream_source
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DataSource:
        """Deserializes the DataSource from a dictionary."""
        return cls(
            delta_table_source=_from_dict(d, "delta_table_source", DeltaTableSource),
            feature_view_source=_from_dict(d, "feature_view_source", FeatureViewSource),
            iceberg_table_source=_from_dict(d, "iceberg_table_source", IcebergTableSource),
            kafka_source=_from_dict(d, "kafka_source", KafkaSource),
            lateness=_from_dict(d, "lateness", SourceLateness),
            request_source=_from_dict(d, "request_source", RequestSource),
            sdp_source=_from_dict(d, "sdp_source", SdpSource),
            stream_source=_from_dict(d, "stream_source", StreamSource),
        )


@dataclass
class DatabricksServiceExceptionWithDetailsProto:
    """Databricks Error that is returned by all Databricks APIs."""

    details: Optional[List[dict]] = None

    error_code: Optional[ErrorCode] = None

    message: Optional[str] = None

    stack_trace: Optional[str] = None

    def as_dict(self) -> dict:
        """Serializes the DatabricksServiceExceptionWithDetailsProto into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.details:
            body["details"] = [v for v in self.details]
        if self.error_code is not None:
            body["error_code"] = self.error_code.value
        if self.message is not None:
            body["message"] = self.message
        if self.stack_trace is not None:
            body["stack_trace"] = self.stack_trace
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DatabricksServiceExceptionWithDetailsProto into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.details:
            body["details"] = self.details
        if self.error_code is not None:
            body["error_code"] = self.error_code
        if self.message is not None:
            body["message"] = self.message
        if self.stack_trace is not None:
            body["stack_trace"] = self.stack_trace
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DatabricksServiceExceptionWithDetailsProto:
        """Deserializes the DatabricksServiceExceptionWithDetailsProto from a dictionary."""
        return cls(
            details=d.get("details", None),
            error_code=_enum(d, "error_code", ErrorCode),
            message=d.get("message", None),
            stack_trace=d.get("stack_trace", None),
        )


@dataclass
class Dataset:
    """Dataset. Represents a reference to data used for training, testing, or evaluation during the
    model development process."""

    name: str
    """The name of the dataset. E.g. “my.uc.table@2” “nyc-taxi-dataset”, “fantastic-elk-3”"""

    digest: str
    """Dataset digest, e.g. an md5 hash of the dataset that uniquely identifies it within datasets of
    the same name."""

    source_type: str
    """The type of the dataset source, e.g. ‘databricks-uc-table’, ‘DBFS’, ‘S3’, ..."""

    source: str
    """Source information for the dataset. Note that the source may not exactly reproduce the dataset
    if it was transformed / modified before use with MLflow."""

    profile: Optional[str] = None
    """The profile of the dataset. Summary statistics for the dataset, such as the number of rows in a
    table, the mean / std / mode of each column in a table, or the number of elements in an array."""

    schema: Optional[str] = None
    """The schema of the dataset. E.g., MLflow ColSpec JSON for a dataframe, MLflow TensorSpec JSON for
    an ndarray, or another schema format."""

    def as_dict(self) -> dict:
        """Serializes the Dataset into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.digest is not None:
            body["digest"] = self.digest
        if self.name is not None:
            body["name"] = self.name
        if self.profile is not None:
            body["profile"] = self.profile
        if self.schema is not None:
            body["schema"] = self.schema
        if self.source is not None:
            body["source"] = self.source
        if self.source_type is not None:
            body["source_type"] = self.source_type
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Dataset into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.digest is not None:
            body["digest"] = self.digest
        if self.name is not None:
            body["name"] = self.name
        if self.profile is not None:
            body["profile"] = self.profile
        if self.schema is not None:
            body["schema"] = self.schema
        if self.source is not None:
            body["source"] = self.source
        if self.source_type is not None:
            body["source_type"] = self.source_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Dataset:
        """Deserializes the Dataset from a dictionary."""
        return cls(
            digest=d.get("digest", None),
            name=d.get("name", None),
            profile=d.get("profile", None),
            schema=d.get("schema", None),
            source=d.get("source", None),
            source_type=d.get("source_type", None),
        )


@dataclass
class DatasetInput:
    """DatasetInput. Represents a dataset and input tags."""

    dataset: Dataset
    """The dataset being used as a Run input."""

    tags: Optional[List[InputTag]] = None
    """A list of tags for the dataset input, e.g. a “context” tag with value “training”"""

    def as_dict(self) -> dict:
        """Serializes the DatasetInput into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dataset:
            body["dataset"] = self.dataset.as_dict()
        if self.tags:
            body["tags"] = [v.as_dict() for v in self.tags]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DatasetInput into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dataset:
            body["dataset"] = self.dataset
        if self.tags:
            body["tags"] = self.tags
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DatasetInput:
        """Deserializes the DatasetInput from a dictionary."""
        return cls(dataset=_from_dict(d, "dataset", Dataset), tags=_repeated_dict(d, "tags", InputTag))


@dataclass
class DatePartition:
    """Optional pruning hint relating a source column to event time."""

    column: str
    """Name of a DATE, TIMESTAMP, TIMESTAMP_NTZ, or formatted STRING column exposed after the source
    transformation. Specify a date column that partitions the source to enable data pruning, making
    training set generation and feature materialization more efficient."""

    spark_datetime_format: Optional[str] = None
    """Spark datetime pattern. Required for STRING columns; omit for DATE, TIMESTAMP, and TIMESTAMP_NTZ
    columns. Pruning uses a single contiguous range of partition values. For formats with recurring
    values, such as MM-dd, this range may include additional partitions or retain all partitions.
    Exact event-time filters still apply."""

    def as_dict(self) -> dict:
        """Serializes the DatePartition into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.column is not None:
            body["column"] = self.column
        if self.spark_datetime_format is not None:
            body["spark_datetime_format"] = self.spark_datetime_format
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DatePartition into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.column is not None:
            body["column"] = self.column
        if self.spark_datetime_format is not None:
            body["spark_datetime_format"] = self.spark_datetime_format
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DatePartition:
        """Deserializes the DatePartition from a dictionary."""
        return cls(column=d.get("column", None), spark_datetime_format=d.get("spark_datetime_format", None))


@dataclass
class DeclarativeFeature:
    """A reference to a Feature."""

    feature: str
    """Three-part Unity Catalog name (catalog.schema.feature) of the Feature."""

    def as_dict(self) -> dict:
        """Serializes the DeclarativeFeature into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.feature is not None:
            body["feature"] = self.feature
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeclarativeFeature into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.feature is not None:
            body["feature"] = self.feature
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeclarativeFeature:
        """Deserializes the DeclarativeFeature from a dictionary."""
        return cls(feature=d.get("feature", None))


@dataclass
class DefaultValue:
    """A default value for a looked-up feature."""

    feature: str
    """Name of the feature: its output name if it is renamed, otherwise its name in the feature table."""

    default_value: Optional[str] = None
    """Default value for the feature."""

    def as_dict(self) -> dict:
        """Serializes the DefaultValue into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.default_value is not None:
            body["default_value"] = self.default_value
        if self.feature is not None:
            body["feature"] = self.feature
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DefaultValue into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.default_value is not None:
            body["default_value"] = self.default_value
        if self.feature is not None:
            body["feature"] = self.feature
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DefaultValue:
        """Deserializes the DefaultValue from a dictionary."""
        return cls(default_value=d.get("default_value", None), feature=d.get("feature", None))


@dataclass
class DeleteCommentResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteCommentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteCommentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteCommentResponse:
        """Deserializes the DeleteCommentResponse from a dictionary."""
        return cls()


@dataclass
class DeleteExperimentResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteExperimentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteExperimentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteExperimentResponse:
        """Deserializes the DeleteExperimentResponse from a dictionary."""
        return cls()


@dataclass
class DeleteLoggedModelResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteLoggedModelResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteLoggedModelResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteLoggedModelResponse:
        """Deserializes the DeleteLoggedModelResponse from a dictionary."""
        return cls()


@dataclass
class DeleteLoggedModelTagResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteLoggedModelTagResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteLoggedModelTagResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteLoggedModelTagResponse:
        """Deserializes the DeleteLoggedModelTagResponse from a dictionary."""
        return cls()


@dataclass
class DeleteModelResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteModelResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteModelResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteModelResponse:
        """Deserializes the DeleteModelResponse from a dictionary."""
        return cls()


@dataclass
class DeleteModelTagResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteModelTagResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteModelTagResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteModelTagResponse:
        """Deserializes the DeleteModelTagResponse from a dictionary."""
        return cls()


@dataclass
class DeleteModelVersionResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteModelVersionResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteModelVersionResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteModelVersionResponse:
        """Deserializes the DeleteModelVersionResponse from a dictionary."""
        return cls()


@dataclass
class DeleteModelVersionTagResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteModelVersionTagResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteModelVersionTagResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteModelVersionTagResponse:
        """Deserializes the DeleteModelVersionTagResponse from a dictionary."""
        return cls()


@dataclass
class DeleteRunResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteRunResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteRunResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteRunResponse:
        """Deserializes the DeleteRunResponse from a dictionary."""
        return cls()


@dataclass
class DeleteRunsResponse:
    runs_deleted: Optional[int] = None
    """The number of runs deleted."""

    def as_dict(self) -> dict:
        """Serializes the DeleteRunsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.runs_deleted is not None:
            body["runs_deleted"] = self.runs_deleted
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteRunsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.runs_deleted is not None:
            body["runs_deleted"] = self.runs_deleted
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteRunsResponse:
        """Deserializes the DeleteRunsResponse from a dictionary."""
        return cls(runs_deleted=d.get("runs_deleted", None))


@dataclass
class DeleteTagResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteTagResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteTagResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteTagResponse:
        """Deserializes the DeleteTagResponse from a dictionary."""
        return cls()


@dataclass
class DeleteTransitionRequestResponse:
    activity: Optional[Activity] = None
    """New activity generated as a result of this operation."""

    def as_dict(self) -> dict:
        """Serializes the DeleteTransitionRequestResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.activity:
            body["activity"] = self.activity.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteTransitionRequestResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.activity:
            body["activity"] = self.activity
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteTransitionRequestResponse:
        """Deserializes the DeleteTransitionRequestResponse from a dictionary."""
        return cls(activity=_from_dict(d, "activity", Activity))


@dataclass
class DeleteWebhookResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteWebhookResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteWebhookResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteWebhookResponse:
        """Deserializes the DeleteWebhookResponse from a dictionary."""
        return cls()


@dataclass
class DeltaTableSource:
    full_name: str
    """The full three-part (catalog, schema, table) name of the Delta table."""

    dataframe_schema: Optional[str] = None
    """Schema of the resulting dataframe after transformations, in Spark StructType JSON format (from
    df.schema.json()). Required if transformation_sql is specified. Example:
    {"type":"struct","fields":[{"name":"col_a","type":"integer","nullable":true,"metadata":{}},{"name":"col_c","type":"integer","nullable":true,"metadata":{}}]}"""

    date_partition: Optional[DatePartition] = None
    """Optional date or ingestion-time pruning configuration. Exact event-time filters still apply.
    Partition/event-time skew must be within the source's settling delay."""

    entity_columns: Optional[List[str]] = None

    filter_condition: Optional[str] = None
    """A single WHERE clause to filter the Delta table before applying transformations. The predicate
    is evaluated for each row."""

    timeseries_column: Optional[str] = None

    transformation_sql: Optional[str] = None
    """A single SQL SELECT expression applied after filter_condition. The expression must contain all
    required columns (e.g., "*, col_a + col_b AS col_c"). If transformation_sql is not provided, all
    columns of the delta table are present in the DataSource dataframe."""

    def as_dict(self) -> dict:
        """Serializes the DeltaTableSource into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dataframe_schema is not None:
            body["dataframe_schema"] = self.dataframe_schema
        if self.date_partition:
            body["date_partition"] = self.date_partition.as_dict()
        if self.entity_columns:
            body["entity_columns"] = [v for v in self.entity_columns]
        if self.filter_condition is not None:
            body["filter_condition"] = self.filter_condition
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.timeseries_column is not None:
            body["timeseries_column"] = self.timeseries_column
        if self.transformation_sql is not None:
            body["transformation_sql"] = self.transformation_sql
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeltaTableSource into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dataframe_schema is not None:
            body["dataframe_schema"] = self.dataframe_schema
        if self.date_partition:
            body["date_partition"] = self.date_partition
        if self.entity_columns:
            body["entity_columns"] = self.entity_columns
        if self.filter_condition is not None:
            body["filter_condition"] = self.filter_condition
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.timeseries_column is not None:
            body["timeseries_column"] = self.timeseries_column
        if self.transformation_sql is not None:
            body["transformation_sql"] = self.transformation_sql
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeltaTableSource:
        """Deserializes the DeltaTableSource from a dictionary."""
        return cls(
            dataframe_schema=d.get("dataframe_schema", None),
            date_partition=_from_dict(d, "date_partition", DatePartition),
            entity_columns=d.get("entity_columns", None),
            filter_condition=d.get("filter_condition", None),
            full_name=d.get("full_name", None),
            timeseries_column=d.get("timeseries_column", None),
            transformation_sql=d.get("transformation_sql", None),
        )


@dataclass
class DetectIssuesResponse:
    """The issue detection run that the request started, or that an earlier request with the same
    ``idempotency_token`` started."""

    issue_detection_run: Optional[IssueDetectionRun] = None
    """The run DetectIssues started."""

    def as_dict(self) -> dict:
        """Serializes the DetectIssuesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.issue_detection_run:
            body["issue_detection_run"] = self.issue_detection_run.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DetectIssuesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.issue_detection_run:
            body["issue_detection_run"] = self.issue_detection_run
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DetectIssuesResponse:
        """Deserializes the DetectIssuesResponse from a dictionary."""
        return cls(issue_detection_run=_from_dict(d, "issue_detection_run", IssueDetectionRun))


@dataclass
class DirectMtlsConfig:
    """Direct connection configs for mTLS, as Kafka Connections do not support mTLS yet."""

    bootstrap_servers: str
    """A comma-separated list of host:port pairs for the Kafka bootstrap servers."""

    mtls_config: MtlsConfig
    """Mutual-TLS authentication configuration."""

    def as_dict(self) -> dict:
        """Serializes the DirectMtlsConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.bootstrap_servers is not None:
            body["bootstrap_servers"] = self.bootstrap_servers
        if self.mtls_config:
            body["mtls_config"] = self.mtls_config.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DirectMtlsConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.bootstrap_servers is not None:
            body["bootstrap_servers"] = self.bootstrap_servers
        if self.mtls_config:
            body["mtls_config"] = self.mtls_config
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DirectMtlsConfig:
        """Deserializes the DirectMtlsConfig from a dictionary."""
        return cls(
            bootstrap_servers=d.get("bootstrap_servers", None), mtls_config=_from_dict(d, "mtls_config", MtlsConfig)
        )


@dataclass
class DirectSchemas:
    """Schema definitions provided directly on the Stream, as opposed to referencing a schema registry.
    To resolve schemas from a registry instead, use SchemaRegistryConfig."""

    key_schema: Optional[SchemaConfig] = None
    """Schema for the message key. This is only used for Kafka streams. For Kafka, at least one of
    payload_schema or key_schema must be specified."""

    payload_schema: Optional[SchemaConfig] = None
    """Schema for the message payload. For Kafka, this is the value schema. Unless the platform
    supports another schema (e.g. keys for Kafka), this must be specified."""

    def as_dict(self) -> dict:
        """Serializes the DirectSchemas into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key_schema:
            body["key_schema"] = self.key_schema.as_dict()
        if self.payload_schema:
            body["payload_schema"] = self.payload_schema.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DirectSchemas into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key_schema:
            body["key_schema"] = self.key_schema
        if self.payload_schema:
            body["payload_schema"] = self.payload_schema
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DirectSchemas:
        """Deserializes the DirectSchemas from a dictionary."""
        return cls(
            key_schema=_from_dict(d, "key_schema", SchemaConfig),
            payload_schema=_from_dict(d, "payload_schema", SchemaConfig),
        )


@dataclass
class EntityBinding:
    """Binds one entity column of a Lookup's upstream Feature to the input that supplies its values."""

    entity: str
    """Specifies the entity column of the upstream Feature."""

    input: InputReference
    """Specifies where the column's values come from."""

    def as_dict(self) -> dict:
        """Serializes the EntityBinding into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.entity is not None:
            body["entity"] = self.entity
        if self.input:
            body["input"] = self.input.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EntityBinding into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.entity is not None:
            body["entity"] = self.entity
        if self.input:
            body["input"] = self.input
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EntityBinding:
        """Deserializes the EntityBinding from a dictionary."""
        return cls(entity=d.get("entity", None), input=_from_dict(d, "input", InputReference))


@dataclass
class EntityColumn:
    name: str
    """The name of the entity column. For Kafka sources, use dot-prefixed path notation to reference
    fields within the key or value schema (e.g., "value.user_id", "key.partition_key"). For nested
    fields, the leaf node name (e.g., "user_id" from "value.trip_details.user_id") is what will be
    present in materialized tables and expected to match at query time. Colon-prefixed notation
    (e.g., "value:user_id") is supported for backwards compatibility but is deprecated; migrate to
    dot notation."""

    def as_dict(self) -> dict:
        """Serializes the EntityColumn into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EntityColumn into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EntityColumn:
        """Deserializes the EntityColumn from a dictionary."""
        return cls(name=d.get("name", None))


class ErrorCode(Enum):
    """Error codes returned by Databricks APIs to indicate specific failure conditions."""

    ABORTED = "ABORTED"
    ALREADY_EXISTS = "ALREADY_EXISTS"
    BAD_REQUEST = "BAD_REQUEST"
    CANCELLED = "CANCELLED"
    CATALOG_ALREADY_EXISTS = "CATALOG_ALREADY_EXISTS"
    CATALOG_DOES_NOT_EXIST = "CATALOG_DOES_NOT_EXIST"
    CATALOG_NOT_EMPTY = "CATALOG_NOT_EMPTY"
    COULD_NOT_ACQUIRE_LOCK = "COULD_NOT_ACQUIRE_LOCK"
    CUSTOMER_UNAUTHORIZED = "CUSTOMER_UNAUTHORIZED"
    DAC_ALREADY_EXISTS = "DAC_ALREADY_EXISTS"
    DAC_DOES_NOT_EXIST = "DAC_DOES_NOT_EXIST"
    DATA_LOSS = "DATA_LOSS"
    DEADLINE_EXCEEDED = "DEADLINE_EXCEEDED"
    DEPLOYMENT_TIMEOUT = "DEPLOYMENT_TIMEOUT"
    DIRECTORY_NOT_EMPTY = "DIRECTORY_NOT_EMPTY"
    DIRECTORY_PROTECTED = "DIRECTORY_PROTECTED"
    DRY_RUN_FAILED = "DRY_RUN_FAILED"
    ENDPOINT_NOT_FOUND = "ENDPOINT_NOT_FOUND"
    EXTERNAL_LOCATION_ALREADY_EXISTS = "EXTERNAL_LOCATION_ALREADY_EXISTS"
    EXTERNAL_LOCATION_DOES_NOT_EXIST = "EXTERNAL_LOCATION_DOES_NOT_EXIST"
    FEATURE_DISABLED = "FEATURE_DISABLED"
    GIT_CONFLICT = "GIT_CONFLICT"
    GIT_REMOTE_ERROR = "GIT_REMOTE_ERROR"
    GIT_SENSITIVE_TOKEN_DETECTED = "GIT_SENSITIVE_TOKEN_DETECTED"
    GIT_UNKNOWN_REF = "GIT_UNKNOWN_REF"
    GIT_URL_NOT_ON_ALLOW_LIST = "GIT_URL_NOT_ON_ALLOW_LIST"
    INSECURE_PARTNER_RESPONSE = "INSECURE_PARTNER_RESPONSE"
    INTERNAL_ERROR = "INTERNAL_ERROR"
    INVALID_PARAMETER_VALUE = "INVALID_PARAMETER_VALUE"
    INVALID_STATE = "INVALID_STATE"
    INVALID_STATE_TRANSITION = "INVALID_STATE_TRANSITION"
    IO_ERROR = "IO_ERROR"
    IPYNB_FILE_IN_REPO = "IPYNB_FILE_IN_REPO"
    MALFORMED_PARTNER_RESPONSE = "MALFORMED_PARTNER_RESPONSE"
    MALFORMED_REQUEST = "MALFORMED_REQUEST"
    MANAGED_RESOURCE_GROUP_DOES_NOT_EXIST = "MANAGED_RESOURCE_GROUP_DOES_NOT_EXIST"
    MAX_BLOCK_SIZE_EXCEEDED = "MAX_BLOCK_SIZE_EXCEEDED"
    MAX_CHILD_NODE_SIZE_EXCEEDED = "MAX_CHILD_NODE_SIZE_EXCEEDED"
    MAX_LIST_SIZE_EXCEEDED = "MAX_LIST_SIZE_EXCEEDED"
    MAX_NOTEBOOK_SIZE_EXCEEDED = "MAX_NOTEBOOK_SIZE_EXCEEDED"
    MAX_READ_SIZE_EXCEEDED = "MAX_READ_SIZE_EXCEEDED"
    METASTORE_ALREADY_EXISTS = "METASTORE_ALREADY_EXISTS"
    METASTORE_DOES_NOT_EXIST = "METASTORE_DOES_NOT_EXIST"
    METASTORE_NOT_EMPTY = "METASTORE_NOT_EMPTY"
    NOT_FOUND = "NOT_FOUND"
    NOT_IMPLEMENTED = "NOT_IMPLEMENTED"
    PARTIAL_DELETE = "PARTIAL_DELETE"
    PERMISSION_DENIED = "PERMISSION_DENIED"
    PERMISSION_NOT_PROPAGATED = "PERMISSION_NOT_PROPAGATED"
    PRINCIPAL_DOES_NOT_EXIST = "PRINCIPAL_DOES_NOT_EXIST"
    PROJECTS_OPERATION_TIMEOUT = "PROJECTS_OPERATION_TIMEOUT"
    PROVIDER_ALREADY_EXISTS = "PROVIDER_ALREADY_EXISTS"
    PROVIDER_DOES_NOT_EXIST = "PROVIDER_DOES_NOT_EXIST"
    PROVIDER_SHARE_NOT_ACCESSIBLE = "PROVIDER_SHARE_NOT_ACCESSIBLE"
    QUOTA_EXCEEDED = "QUOTA_EXCEEDED"
    RECIPIENT_ALREADY_EXISTS = "RECIPIENT_ALREADY_EXISTS"
    RECIPIENT_DOES_NOT_EXIST = "RECIPIENT_DOES_NOT_EXIST"
    REQUEST_LIMIT_EXCEEDED = "REQUEST_LIMIT_EXCEEDED"
    RESOURCE_ALREADY_EXISTS = "RESOURCE_ALREADY_EXISTS"
    RESOURCE_CONFLICT = "RESOURCE_CONFLICT"
    RESOURCE_DOES_NOT_EXIST = "RESOURCE_DOES_NOT_EXIST"
    RESOURCE_EXHAUSTED = "RESOURCE_EXHAUSTED"
    RESOURCE_LIMIT_EXCEEDED = "RESOURCE_LIMIT_EXCEEDED"
    SCHEMA_ALREADY_EXISTS = "SCHEMA_ALREADY_EXISTS"
    SCHEMA_DOES_NOT_EXIST = "SCHEMA_DOES_NOT_EXIST"
    SCHEMA_NOT_EMPTY = "SCHEMA_NOT_EMPTY"
    SEARCH_QUERY_TOO_LONG = "SEARCH_QUERY_TOO_LONG"
    SEARCH_QUERY_TOO_SHORT = "SEARCH_QUERY_TOO_SHORT"
    SERVICE_UNDER_MAINTENANCE = "SERVICE_UNDER_MAINTENANCE"
    SHARE_ALREADY_EXISTS = "SHARE_ALREADY_EXISTS"
    SHARE_DOES_NOT_EXIST = "SHARE_DOES_NOT_EXIST"
    STORAGE_CREDENTIAL_ALREADY_EXISTS = "STORAGE_CREDENTIAL_ALREADY_EXISTS"
    STORAGE_CREDENTIAL_DOES_NOT_EXIST = "STORAGE_CREDENTIAL_DOES_NOT_EXIST"
    TABLE_ALREADY_EXISTS = "TABLE_ALREADY_EXISTS"
    TABLE_DOES_NOT_EXIST = "TABLE_DOES_NOT_EXIST"
    TEMPORARILY_UNAVAILABLE = "TEMPORARILY_UNAVAILABLE"
    UNAUTHENTICATED = "UNAUTHENTICATED"
    UNAVAILABLE = "UNAVAILABLE"
    UNKNOWN = "UNKNOWN"
    UNPARSEABLE_HTTP_ERROR = "UNPARSEABLE_HTTP_ERROR"
    WORKSPACE_TEMPORARILY_UNAVAILABLE = "WORKSPACE_TEMPORARILY_UNAVAILABLE"


@dataclass
class Experiment:
    """An experiment and its metadata."""

    artifact_location: Optional[str] = None
    """URI of the location where the artifacts of the experiment's runs are stored. Experiments created
    without an explicit location use MLflow-managed storage under
    ``dbfs:/databricks/mlflow-tracking/<experiment_id>``."""

    creation_time: Optional[int] = None
    """Time when the experiment was created, as a Unix timestamp in milliseconds."""

    experiment_id: Optional[str] = None
    """Unique identifier for the experiment."""

    last_update_time: Optional[int] = None
    """Time when the experiment metadata was last updated, as a Unix timestamp in milliseconds."""

    lifecycle_stage: Optional[str] = None
    """Current life cycle stage of the experiment: ``active`` or ``deleted``. Deleted experiments are
    excluded from list and search results unless ``view_type`` requests them, and can be restored
    until they are permanently deleted."""

    name: Optional[str] = None
    """Name of the experiment. A workspace experiment is named by its absolute path in the workspace; a
    notebook experiment has the path of its notebook."""

    tags: Optional[List[ExperimentTag]] = None
    """Tags set on the experiment, as key-value pairs, including system tags such as ``mlflow.ownerId``
    that MLflow maintains."""

    trace_location: Optional[ExperimentTraceLocation] = None
    """The location where the experiment's traces are stored. Unset when traces are stored in the
    default MLflow backend. This field cannot be updated after the experiment is created."""

    def as_dict(self) -> dict:
        """Serializes the Experiment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.artifact_location is not None:
            body["artifact_location"] = self.artifact_location
        if self.creation_time is not None:
            body["creation_time"] = self.creation_time
        if self.experiment_id is not None:
            body["experiment_id"] = self.experiment_id
        if self.last_update_time is not None:
            body["last_update_time"] = self.last_update_time
        if self.lifecycle_stage is not None:
            body["lifecycle_stage"] = self.lifecycle_stage
        if self.name is not None:
            body["name"] = self.name
        if self.tags:
            body["tags"] = [v.as_dict() for v in self.tags]
        if self.trace_location:
            body["trace_location"] = self.trace_location.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Experiment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.artifact_location is not None:
            body["artifact_location"] = self.artifact_location
        if self.creation_time is not None:
            body["creation_time"] = self.creation_time
        if self.experiment_id is not None:
            body["experiment_id"] = self.experiment_id
        if self.last_update_time is not None:
            body["last_update_time"] = self.last_update_time
        if self.lifecycle_stage is not None:
            body["lifecycle_stage"] = self.lifecycle_stage
        if self.name is not None:
            body["name"] = self.name
        if self.tags:
            body["tags"] = self.tags
        if self.trace_location:
            body["trace_location"] = self.trace_location
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Experiment:
        """Deserializes the Experiment from a dictionary."""
        return cls(
            artifact_location=d.get("artifact_location", None),
            creation_time=_int64(d, "creation_time"),
            experiment_id=d.get("experiment_id", None),
            last_update_time=_int64(d, "last_update_time"),
            lifecycle_stage=d.get("lifecycle_stage", None),
            name=d.get("name", None),
            tags=_repeated_dict(d, "tags", ExperimentTag),
            trace_location=_from_dict(d, "trace_location", ExperimentTraceLocation),
        )


@dataclass
class ExperimentAccessControlRequest:
    group_name: Optional[str] = None
    """name of the group"""

    permission_level: Optional[ExperimentPermissionLevel] = None

    service_principal_name: Optional[str] = None
    """application ID of a service principal"""

    user_name: Optional[str] = None
    """name of the user"""

    def as_dict(self) -> dict:
        """Serializes the ExperimentAccessControlRequest into a dictionary suitable for use as a JSON request body."""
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
        """Serializes the ExperimentAccessControlRequest into a shallow dictionary of its immediate attributes."""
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
    def from_dict(cls, d: Dict[str, Any]) -> ExperimentAccessControlRequest:
        """Deserializes the ExperimentAccessControlRequest from a dictionary."""
        return cls(
            group_name=d.get("group_name", None),
            permission_level=_enum(d, "permission_level", ExperimentPermissionLevel),
            service_principal_name=d.get("service_principal_name", None),
            user_name=d.get("user_name", None),
        )


@dataclass
class ExperimentAccessControlResponse:
    all_permissions: Optional[List[ExperimentPermission]] = None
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
        """Serializes the ExperimentAccessControlResponse into a dictionary suitable for use as a JSON request body."""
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
        """Serializes the ExperimentAccessControlResponse into a shallow dictionary of its immediate attributes."""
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
    def from_dict(cls, d: Dict[str, Any]) -> ExperimentAccessControlResponse:
        """Deserializes the ExperimentAccessControlResponse from a dictionary."""
        return cls(
            all_permissions=_repeated_dict(d, "all_permissions", ExperimentPermission),
            display_name=d.get("display_name", None),
            group_name=d.get("group_name", None),
            service_principal_name=d.get("service_principal_name", None),
            user_name=d.get("user_name", None),
        )


@dataclass
class ExperimentPermission:
    inherited: Optional[bool] = None

    inherited_from_object: Optional[List[str]] = None

    permission_level: Optional[ExperimentPermissionLevel] = None

    def as_dict(self) -> dict:
        """Serializes the ExperimentPermission into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.inherited is not None:
            body["inherited"] = self.inherited
        if self.inherited_from_object:
            body["inherited_from_object"] = [v for v in self.inherited_from_object]
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExperimentPermission into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.inherited is not None:
            body["inherited"] = self.inherited
        if self.inherited_from_object:
            body["inherited_from_object"] = self.inherited_from_object
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExperimentPermission:
        """Deserializes the ExperimentPermission from a dictionary."""
        return cls(
            inherited=d.get("inherited", None),
            inherited_from_object=d.get("inherited_from_object", None),
            permission_level=_enum(d, "permission_level", ExperimentPermissionLevel),
        )


class ExperimentPermissionLevel(Enum):
    """Permission level"""

    CAN_EDIT = "CAN_EDIT"
    CAN_MANAGE = "CAN_MANAGE"
    CAN_READ = "CAN_READ"


@dataclass
class ExperimentPermissions:
    access_control_list: Optional[List[ExperimentAccessControlResponse]] = None

    object_id: Optional[str] = None

    object_type: Optional[str] = None

    def as_dict(self) -> dict:
        """Serializes the ExperimentPermissions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_control_list:
            body["access_control_list"] = [v.as_dict() for v in self.access_control_list]
        if self.object_id is not None:
            body["object_id"] = self.object_id
        if self.object_type is not None:
            body["object_type"] = self.object_type
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExperimentPermissions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_control_list:
            body["access_control_list"] = self.access_control_list
        if self.object_id is not None:
            body["object_id"] = self.object_id
        if self.object_type is not None:
            body["object_type"] = self.object_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExperimentPermissions:
        """Deserializes the ExperimentPermissions from a dictionary."""
        return cls(
            access_control_list=_repeated_dict(d, "access_control_list", ExperimentAccessControlResponse),
            object_id=d.get("object_id", None),
            object_type=d.get("object_type", None),
        )


@dataclass
class ExperimentPermissionsDescription:
    description: Optional[str] = None

    permission_level: Optional[ExperimentPermissionLevel] = None

    def as_dict(self) -> dict:
        """Serializes the ExperimentPermissionsDescription into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.description is not None:
            body["description"] = self.description
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExperimentPermissionsDescription into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.description is not None:
            body["description"] = self.description
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExperimentPermissionsDescription:
        """Deserializes the ExperimentPermissionsDescription from a dictionary."""
        return cls(
            description=d.get("description", None),
            permission_level=_enum(d, "permission_level", ExperimentPermissionLevel),
        )


@dataclass
class ExperimentTag:
    """A tag for an experiment."""

    key: Optional[str] = None
    """The tag key. Keys are at most 255 characters long."""

    value: Optional[str] = None
    """The tag value. Values are at most 65535 characters long."""

    def as_dict(self) -> dict:
        """Serializes the ExperimentTag into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExperimentTag into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExperimentTag:
        """Deserializes the ExperimentTag from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


@dataclass
class ExperimentTraceLocation:
    """The storage location for an experiment's traces."""

    uc_trace_location: Optional[UcTraceLocation] = None
    """A Unity Catalog schema where the experiment's traces are stored as Delta tables."""

    def as_dict(self) -> dict:
        """Serializes the ExperimentTraceLocation into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.uc_trace_location:
            body["uc_trace_location"] = self.uc_trace_location.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExperimentTraceLocation into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.uc_trace_location:
            body["uc_trace_location"] = self.uc_trace_location
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExperimentTraceLocation:
        """Deserializes the ExperimentTraceLocation from a dictionary."""
        return cls(uc_trace_location=_from_dict(d, "uc_trace_location", UcTraceLocation))


@dataclass
class ExternalTrigger:
    """A trigger that disables automatic materialization, including the initial run at creation. Runs
    are instead triggered through the ``TriggerMaterializationSet`` API. Supported only for batch
    materializations in a materialization set."""

    def as_dict(self) -> dict:
        """Serializes the ExternalTrigger into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalTrigger into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalTrigger:
        """Deserializes the ExternalTrigger from a dictionary."""
        return cls()


@dataclass
class Feature:
    full_name: str
    """The full three-part name (catalog, schema, name) of the feature."""

    source: DataSource
    """The data source of the feature."""

    function: Function
    """The function by which the feature is computed."""

    catalog_name: Optional[str] = None
    """Name of parent catalog."""

    created_at: Optional[Timestamp] = None
    """Time at which this feature was created."""

    created_by: Optional[str] = None
    """Username of the feature creator."""

    description: Optional[str] = None
    """The description of the feature."""

    entities: Optional[List[EntityColumn]] = None
    """The entity columns for the feature, used as aggregation keys and for query-time lookup. Optional
    since entities are not set for RequestSource features or on-demand calculated features."""

    filter_condition: Optional[str] = None

    inputs: Optional[List[str]] = None

    lineage_context: Optional[LineageContext] = None
    """Lineage context information for this feature. WARNING: This field is primarily intended for
    internal use by Databricks systems and is automatically populated when features are created
    through Databricks notebooks or jobs. Users should not manually set this field as incorrect
    values may lead to inaccurate lineage tracking or unexpected behavior. This field will be set by
    feature-engineering client and should be left unset by SDK and terraform users."""

    name: Optional[str] = None
    """Name of the feature, extracted from the full three-part name (catalog.schema.name)."""

    output_type_text: Optional[str] = None
    """Output type in Databricks SQL DDL (e.g., "BIGINT", "DECIMAL(10,2)", "ARRAY<STRING>",
    "STRUCTname:STRING")."""

    schema_name: Optional[str] = None
    """Name of parent schema relative to its parent catalog."""

    time_window: Optional[TimeWindow] = None

    timeseries_column: Optional[TimeseriesColumn] = None
    """Column recording time, used for point-in-time joins, backfills, and aggregations. Optional since
    a timeseries column is not set for RequestSource features or on-demand calculated features."""

    def as_dict(self) -> dict:
        """Serializes the Feature into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.created_at is not None:
            body["created_at"] = self.created_at.ToJsonString()
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.description is not None:
            body["description"] = self.description
        if self.entities:
            body["entities"] = [v.as_dict() for v in self.entities]
        if self.filter_condition is not None:
            body["filter_condition"] = self.filter_condition
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.function:
            body["function"] = self.function.as_dict()
        if self.inputs:
            body["inputs"] = [v for v in self.inputs]
        if self.lineage_context:
            body["lineage_context"] = self.lineage_context.as_dict()
        if self.name is not None:
            body["name"] = self.name
        if self.output_type_text is not None:
            body["output_type_text"] = self.output_type_text
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.source:
            body["source"] = self.source.as_dict()
        if self.time_window:
            body["time_window"] = self.time_window.as_dict()
        if self.timeseries_column:
            body["timeseries_column"] = self.timeseries_column.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Feature into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.description is not None:
            body["description"] = self.description
        if self.entities:
            body["entities"] = self.entities
        if self.filter_condition is not None:
            body["filter_condition"] = self.filter_condition
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.function:
            body["function"] = self.function
        if self.inputs:
            body["inputs"] = self.inputs
        if self.lineage_context:
            body["lineage_context"] = self.lineage_context
        if self.name is not None:
            body["name"] = self.name
        if self.output_type_text is not None:
            body["output_type_text"] = self.output_type_text
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.source:
            body["source"] = self.source
        if self.time_window:
            body["time_window"] = self.time_window
        if self.timeseries_column:
            body["timeseries_column"] = self.timeseries_column
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Feature:
        """Deserializes the Feature from a dictionary."""
        return cls(
            catalog_name=d.get("catalog_name", None),
            created_at=_timestamp(d, "created_at"),
            created_by=d.get("created_by", None),
            description=d.get("description", None),
            entities=_repeated_dict(d, "entities", EntityColumn),
            filter_condition=d.get("filter_condition", None),
            full_name=d.get("full_name", None),
            function=_from_dict(d, "function", Function),
            inputs=d.get("inputs", None),
            lineage_context=_from_dict(d, "lineage_context", LineageContext),
            name=d.get("name", None),
            output_type_text=d.get("output_type_text", None),
            schema_name=d.get("schema_name", None),
            source=_from_dict(d, "source", DataSource),
            time_window=_from_dict(d, "time_window", TimeWindow),
            timeseries_column=_from_dict(d, "timeseries_column", TimeseriesColumn),
        )


@dataclass
class FeatureBackfillStatus:
    """Backfill status of one requested feature."""

    date_statuses: Optional[List[BackfillDateRangeStatus]] = None
    """Status of each output date range. The statuses cover each requested range plus one window after
    its end, or only the requested ranges when range_mode is OUTPUT_RANGE. Adjacent ranges with the
    same state and phase are merged. Failed ranges appear while the backfill is still running and
    turn SUCCEEDED if a retry succeeds; empty for column-selection features and for a feature
    deleted after the backfill was submitted."""

    feature_full_name: Optional[str] = None
    """Full name of the feature."""

    def as_dict(self) -> dict:
        """Serializes the FeatureBackfillStatus into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.date_statuses:
            body["date_statuses"] = [v.as_dict() for v in self.date_statuses]
        if self.feature_full_name is not None:
            body["feature_full_name"] = self.feature_full_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureBackfillStatus into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.date_statuses:
            body["date_statuses"] = self.date_statuses
        if self.feature_full_name is not None:
            body["feature_full_name"] = self.feature_full_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureBackfillStatus:
        """Deserializes the FeatureBackfillStatus from a dictionary."""
        return cls(
            date_statuses=_repeated_dict(d, "date_statuses", BackfillDateRangeStatus),
            feature_full_name=d.get("feature_full_name", None),
        )


@dataclass
class FeatureFunction:
    """A Python UDF that computes a feature."""

    udf: str
    """Three-part name of the Python UDF."""

    input_bindings: Optional[List[FeatureFunctionInputBinding]] = None
    """Bindings of the UDF's parameters to features. Order is not significant, and GetFeatureSpec can
    return them in a different order."""

    output: Optional[str] = None
    """Output name of the feature that the UDF computes."""

    def as_dict(self) -> dict:
        """Serializes the FeatureFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.input_bindings:
            body["input_bindings"] = [v.as_dict() for v in self.input_bindings]
        if self.output is not None:
            body["output"] = self.output
        if self.udf is not None:
            body["udf"] = self.udf
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.input_bindings:
            body["input_bindings"] = self.input_bindings
        if self.output is not None:
            body["output"] = self.output
        if self.udf is not None:
            body["udf"] = self.udf
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureFunction:
        """Deserializes the FeatureFunction from a dictionary."""
        return cls(
            input_bindings=_repeated_dict(d, "input_bindings", FeatureFunctionInputBinding),
            output=d.get("output", None),
            udf=d.get("udf", None),
        )


@dataclass
class FeatureFunctionInputBinding:
    """Binds one parameter of the UDF to a feature."""

    parameter: str
    """Name of the UDF parameter."""

    bound_feature: str
    """Name of the feature bound to the parameter."""

    def as_dict(self) -> dict:
        """Serializes the FeatureFunctionInputBinding into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.bound_feature is not None:
            body["bound_feature"] = self.bound_feature
        if self.parameter is not None:
            body["parameter"] = self.parameter
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureFunctionInputBinding into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.bound_feature is not None:
            body["bound_feature"] = self.bound_feature
        if self.parameter is not None:
            body["parameter"] = self.parameter
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureFunctionInputBinding:
        """Deserializes the FeatureFunctionInputBinding from a dictionary."""
        return cls(bound_feature=d.get("bound_feature", None), parameter=d.get("parameter", None))


@dataclass
class FeatureLineage:
    feature_specs: Optional[List[FeatureLineageFeatureSpec]] = None
    """List of feature specs that contain this feature."""

    models: Optional[List[FeatureLineageModel]] = None
    """List of Unity Catalog models that were trained on this feature."""

    online_features: Optional[List[FeatureLineageOnlineFeature]] = None
    """List of online features that use this feature as source."""

    def as_dict(self) -> dict:
        """Serializes the FeatureLineage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.feature_specs:
            body["feature_specs"] = [v.as_dict() for v in self.feature_specs]
        if self.models:
            body["models"] = [v.as_dict() for v in self.models]
        if self.online_features:
            body["online_features"] = [v.as_dict() for v in self.online_features]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureLineage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.feature_specs:
            body["feature_specs"] = self.feature_specs
        if self.models:
            body["models"] = self.models
        if self.online_features:
            body["online_features"] = self.online_features
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureLineage:
        """Deserializes the FeatureLineage from a dictionary."""
        return cls(
            feature_specs=_repeated_dict(d, "feature_specs", FeatureLineageFeatureSpec),
            models=_repeated_dict(d, "models", FeatureLineageModel),
            online_features=_repeated_dict(d, "online_features", FeatureLineageOnlineFeature),
        )


@dataclass
class FeatureLineageFeatureSpec:
    name: Optional[str] = None
    """The full name of the feature spec in Unity Catalog."""

    def as_dict(self) -> dict:
        """Serializes the FeatureLineageFeatureSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureLineageFeatureSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureLineageFeatureSpec:
        """Deserializes the FeatureLineageFeatureSpec from a dictionary."""
        return cls(name=d.get("name", None))


@dataclass
class FeatureLineageModel:
    name: Optional[str] = None
    """The full name of the model in Unity Catalog."""

    version: Optional[int] = None
    """The version of the model."""

    def as_dict(self) -> dict:
        """Serializes the FeatureLineageModel into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureLineageModel into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureLineageModel:
        """Deserializes the FeatureLineageModel from a dictionary."""
        return cls(name=d.get("name", None), version=_int64(d, "version"))


@dataclass
class FeatureLineageOnlineFeature:
    feature_name: Optional[str] = None
    """The name of the online feature (column name)."""

    table_name: Optional[str] = None
    """The full name of the online table in Unity Catalog."""

    def as_dict(self) -> dict:
        """Serializes the FeatureLineageOnlineFeature into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.feature_name is not None:
            body["feature_name"] = self.feature_name
        if self.table_name is not None:
            body["table_name"] = self.table_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureLineageOnlineFeature into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.feature_name is not None:
            body["feature_name"] = self.feature_name
        if self.table_name is not None:
            body["table_name"] = self.table_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureLineageOnlineFeature:
        """Deserializes the FeatureLineageOnlineFeature from a dictionary."""
        return cls(feature_name=d.get("feature_name", None), table_name=d.get("table_name", None))


@dataclass
class FeatureList:
    """Feature list wrap all the features for a model version"""

    features: Optional[List[LinkedFeature]] = None

    def as_dict(self) -> dict:
        """Serializes the FeatureList into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.features:
            body["features"] = [v.as_dict() for v in self.features]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureList into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.features:
            body["features"] = self.features
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureList:
        """Deserializes the FeatureList from a dictionary."""
        return cls(features=_repeated_dict(d, "features", LinkedFeature))


@dataclass
class FeatureLookup:
    """Features to look up from a feature table."""

    table: str
    """Three-part name of the feature table."""

    lookup_keys: List[str]
    """Keys to use when joining with the feature table."""

    default_values: Optional[List[DefaultValue]] = None
    """Default values for features. Order is not significant, and GetFeatureSpec can return them in a
    different order."""

    feature_names: Optional[List[str]] = None
    """Names of the features to look up, or empty to look up every feature in the table."""

    lookback_window: Optional[Duration] = None
    """Lookback window to use when performing point-in-time lookup."""

    rename_outputs: Optional[List[RenameOutput]] = None
    """Output names for features, in place of their names in the feature table. Order is not
    significant, and GetFeatureSpec can return them in a different order."""

    timestamp_lookup_keys: Optional[List[str]] = None
    """Keys to use when performing point-in-time lookup."""

    def as_dict(self) -> dict:
        """Serializes the FeatureLookup into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.default_values:
            body["default_values"] = [v.as_dict() for v in self.default_values]
        if self.feature_names:
            body["feature_names"] = [v for v in self.feature_names]
        if self.lookback_window is not None:
            body["lookback_window"] = self.lookback_window.ToJsonString()
        if self.lookup_keys:
            body["lookup_keys"] = [v for v in self.lookup_keys]
        if self.rename_outputs:
            body["rename_outputs"] = [v.as_dict() for v in self.rename_outputs]
        if self.table is not None:
            body["table"] = self.table
        if self.timestamp_lookup_keys:
            body["timestamp_lookup_keys"] = [v for v in self.timestamp_lookup_keys]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureLookup into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.default_values:
            body["default_values"] = self.default_values
        if self.feature_names:
            body["feature_names"] = self.feature_names
        if self.lookback_window is not None:
            body["lookback_window"] = self.lookback_window
        if self.lookup_keys:
            body["lookup_keys"] = self.lookup_keys
        if self.rename_outputs:
            body["rename_outputs"] = self.rename_outputs
        if self.table is not None:
            body["table"] = self.table
        if self.timestamp_lookup_keys:
            body["timestamp_lookup_keys"] = self.timestamp_lookup_keys
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureLookup:
        """Deserializes the FeatureLookup from a dictionary."""
        return cls(
            default_values=_repeated_dict(d, "default_values", DefaultValue),
            feature_names=d.get("feature_names", None),
            lookback_window=_duration(d, "lookback_window"),
            lookup_keys=d.get("lookup_keys", None),
            rename_outputs=_repeated_dict(d, "rename_outputs", RenameOutput),
            table=d.get("table", None),
            timestamp_lookup_keys=d.get("timestamp_lookup_keys", None),
        )


@dataclass
class FeatureReference:
    """A reference to one registered upstream Feature. A message rather than a bare name so an upstream
    can later be pinned more precisely (e.g. by version) without a breaking type change."""

    feature: str
    """The three-part full name of the upstream Feature."""

    def as_dict(self) -> dict:
        """Serializes the FeatureReference into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.feature is not None:
            body["feature"] = self.feature
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureReference into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.feature is not None:
            body["feature"] = self.feature
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureReference:
        """Deserializes the FeatureReference from a dictionary."""
        return cls(feature=d.get("feature", None))


@dataclass
class FeatureSpec:
    """A named set of features to serve, stored as a Unity Catalog function."""

    name: str
    """Three-part name (catalog.schema.feature_spec) of the feature spec."""

    exclude_columns: Optional[List[str]] = None
    """Output names of columns to leave out of the feature spec. Order is not significant, and
    GetFeatureSpec can return them in a different order."""

    extra_pip_requirements: Optional[PipRequirements] = None
    """Extra pip requirements to install in the serving container, in addition to the defaults and
    those resolved from the features."""

    features: Optional[List[Features]] = None
    """The Features (either a declarative one, or a lookup from a feature table, or a feature function)
    to serve. A declarative feature (``DeclarativeFeature``) cannot be combined with lookups
    (``FeatureLookup``) and functions (``FeatureFunction``) in one feature spec."""

    def as_dict(self) -> dict:
        """Serializes the FeatureSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.exclude_columns:
            body["exclude_columns"] = [v for v in self.exclude_columns]
        if self.extra_pip_requirements:
            body["extra_pip_requirements"] = self.extra_pip_requirements.as_dict()
        if self.features:
            body["features"] = [v.as_dict() for v in self.features]
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.exclude_columns:
            body["exclude_columns"] = self.exclude_columns
        if self.extra_pip_requirements:
            body["extra_pip_requirements"] = self.extra_pip_requirements
        if self.features:
            body["features"] = self.features
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureSpec:
        """Deserializes the FeatureSpec from a dictionary."""
        return cls(
            exclude_columns=d.get("exclude_columns", None),
            extra_pip_requirements=_from_dict(d, "extra_pip_requirements", PipRequirements),
            features=_repeated_dict(d, "features", Features),
            name=d.get("name", None),
        )


@dataclass
class FeatureTag:
    """Represents a tag on a feature in a feature table."""

    key: str

    value: Optional[str] = None

    def as_dict(self) -> dict:
        """Serializes the FeatureTag into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureTag into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureTag:
        """Deserializes the FeatureTag from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


@dataclass
class FeatureViewSource:
    """A data source composed from registered upstream Features."""

    feature_references: Optional[List[FeatureReference]] = None
    """The upstream Features this source reads. Must include at least one feature."""

    def as_dict(self) -> dict:
        """Serializes the FeatureViewSource into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.feature_references:
            body["feature_references"] = [v.as_dict() for v in self.feature_references]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FeatureViewSource into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.feature_references:
            body["feature_references"] = self.feature_references
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FeatureViewSource:
        """Deserializes the FeatureViewSource from a dictionary."""
        return cls(feature_references=_repeated_dict(d, "feature_references", FeatureReference))


@dataclass
class Features:
    """One entry of a feature spec: a Feature, a feature table lookup, or a feature function."""

    declarative_feature: Optional[DeclarativeFeature] = None
    """A Feature, referenced by its three-part Unity Catalog name."""

    feature_function: Optional[FeatureFunction] = None
    """A feature function."""

    feature_lookup: Optional[FeatureLookup] = None
    """A feature table lookup."""

    def as_dict(self) -> dict:
        """Serializes the Features into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.declarative_feature:
            body["declarative_feature"] = self.declarative_feature.as_dict()
        if self.feature_function:
            body["feature_function"] = self.feature_function.as_dict()
        if self.feature_lookup:
            body["feature_lookup"] = self.feature_lookup.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Features into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.declarative_feature:
            body["declarative_feature"] = self.declarative_feature
        if self.feature_function:
            body["feature_function"] = self.feature_function
        if self.feature_lookup:
            body["feature_lookup"] = self.feature_lookup
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Features:
        """Deserializes the Features from a dictionary."""
        return cls(
            declarative_feature=_from_dict(d, "declarative_feature", DeclarativeFeature),
            feature_function=_from_dict(d, "feature_function", FeatureFunction),
            feature_lookup=_from_dict(d, "feature_lookup", FeatureLookup),
        )


@dataclass
class FieldDefinition:
    """A single field definition within a FlatSchema, specifying the field name and its scalar data
    type. Does not support nested or complex types (arrays, maps, structs)."""

    name: str
    """The name of the field."""

    data_type: ScalarDataType
    """The scalar data type of the field."""

    def as_dict(self) -> dict:
        """Serializes the FieldDefinition into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.data_type is not None:
            body["data_type"] = self.data_type.value
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FieldDefinition into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.data_type is not None:
            body["data_type"] = self.data_type
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FieldDefinition:
        """Deserializes the FieldDefinition from a dictionary."""
        return cls(data_type=_enum(d, "data_type", ScalarDataType), name=d.get("name", None))


@dataclass
class FileInfo:
    """Metadata of a single artifact file or directory."""

    file_size: Optional[int] = None
    """The size in bytes of the file. Unset for directories."""

    is_dir: Optional[bool] = None
    """Whether the path is a directory."""

    path: Optional[str] = None
    """The path relative to the root artifact directory run."""

    def as_dict(self) -> dict:
        """Serializes the FileInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.file_size is not None:
            body["file_size"] = self.file_size
        if self.is_dir is not None:
            body["is_dir"] = self.is_dir
        if self.path is not None:
            body["path"] = self.path
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FileInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.file_size is not None:
            body["file_size"] = self.file_size
        if self.is_dir is not None:
            body["is_dir"] = self.is_dir
        if self.path is not None:
            body["path"] = self.path
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FileInfo:
        """Deserializes the FileInfo from a dictionary."""
        return cls(file_size=_int64(d, "file_size"), is_dir=d.get("is_dir", None), path=d.get("path", None))


@dataclass
class FinalizeLoggedModelResponse:
    model: Optional[LoggedModel] = None
    """The updated logged model."""

    def as_dict(self) -> dict:
        """Serializes the FinalizeLoggedModelResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model:
            body["model"] = self.model.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FinalizeLoggedModelResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model:
            body["model"] = self.model
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FinalizeLoggedModelResponse:
        """Deserializes the FinalizeLoggedModelResponse from a dictionary."""
        return cls(model=_from_dict(d, "model", LoggedModel))


@dataclass
class FirstDistinctFunction:
    """Returns the first N distinct values, ordered by the feature's timeseries column."""

    input: str
    """The input column from which the first N distinct values are returned."""

    n: int
    """The number of distinct values to return."""

    ignore_nulls: Optional[bool] = None
    """When true, rows whose input is NULL are skipped."""

    def as_dict(self) -> dict:
        """Serializes the FirstDistinctFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.ignore_nulls is not None:
            body["ignore_nulls"] = self.ignore_nulls
        if self.input is not None:
            body["input"] = self.input
        if self.n is not None:
            body["n"] = self.n
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FirstDistinctFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.ignore_nulls is not None:
            body["ignore_nulls"] = self.ignore_nulls
        if self.input is not None:
            body["input"] = self.input
        if self.n is not None:
            body["n"] = self.n
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FirstDistinctFunction:
        """Deserializes the FirstDistinctFunction from a dictionary."""
        return cls(ignore_nulls=d.get("ignore_nulls", None), input=d.get("input", None), n=_int64(d, "n"))


@dataclass
class FirstFunction:
    """Returns the first value."""

    input: str
    """The input column from which the first value is returned."""

    ignore_nulls: Optional[bool] = None
    """When true, rows whose input is NULL are skipped."""

    def as_dict(self) -> dict:
        """Serializes the FirstFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.ignore_nulls is not None:
            body["ignore_nulls"] = self.ignore_nulls
        if self.input is not None:
            body["input"] = self.input
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FirstFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.ignore_nulls is not None:
            body["ignore_nulls"] = self.ignore_nulls
        if self.input is not None:
            body["input"] = self.input
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FirstFunction:
        """Deserializes the FirstFunction from a dictionary."""
        return cls(ignore_nulls=d.get("ignore_nulls", None), input=d.get("input", None))


@dataclass
class FirstNFunction:
    """Returns the first N values, ordered by the feature's timeseries column."""

    input: str
    """The input column from which the first N values are returned."""

    n: int
    """The number of values to return."""

    ignore_nulls: Optional[bool] = None
    """When true, rows whose input is NULL are skipped."""

    def as_dict(self) -> dict:
        """Serializes the FirstNFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.ignore_nulls is not None:
            body["ignore_nulls"] = self.ignore_nulls
        if self.input is not None:
            body["input"] = self.input
        if self.n is not None:
            body["n"] = self.n
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FirstNFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.ignore_nulls is not None:
            body["ignore_nulls"] = self.ignore_nulls
        if self.input is not None:
            body["input"] = self.input
        if self.n is not None:
            body["n"] = self.n
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FirstNFunction:
        """Deserializes the FirstNFunction from a dictionary."""
        return cls(ignore_nulls=d.get("ignore_nulls", None), input=d.get("input", None), n=_int64(d, "n"))


@dataclass
class FlatSchema:
    """A flat (non-nested) schema for request-time fields, defined as an ordered list of field
    definitions. This schema only supports scalar types."""

    fields: List[FieldDefinition]
    """The list of fields in this schema."""

    def as_dict(self) -> dict:
        """Serializes the FlatSchema into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.fields:
            body["fields"] = [v.as_dict() for v in self.fields]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FlatSchema into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.fields:
            body["fields"] = self.fields
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FlatSchema:
        """Deserializes the FlatSchema from a dictionary."""
        return cls(fields=_repeated_dict(d, "fields", FieldDefinition))


@dataclass
class ForecastingExperiment:
    """Represents a forecasting experiment with its unique identifier, URL, and state."""

    experiment_id: Optional[str] = None
    """The unique ID for the forecasting experiment."""

    experiment_page_url: Optional[str] = None
    """The URL to the forecasting experiment page."""

    state: Optional[ForecastingExperimentState] = None
    """The current state of the forecasting experiment."""

    def as_dict(self) -> dict:
        """Serializes the ForecastingExperiment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.experiment_id is not None:
            body["experiment_id"] = self.experiment_id
        if self.experiment_page_url is not None:
            body["experiment_page_url"] = self.experiment_page_url
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ForecastingExperiment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.experiment_id is not None:
            body["experiment_id"] = self.experiment_id
        if self.experiment_page_url is not None:
            body["experiment_page_url"] = self.experiment_page_url
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ForecastingExperiment:
        """Deserializes the ForecastingExperiment from a dictionary."""
        return cls(
            experiment_id=d.get("experiment_id", None),
            experiment_page_url=d.get("experiment_page_url", None),
            state=_enum(d, "state", ForecastingExperimentState),
        )


class ForecastingExperimentState(Enum):
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SUCCEEDED = "SUCCEEDED"


@dataclass
class Function:
    aggregation_function: Optional[AggregationFunction] = None
    """An aggregation function applied over a time window."""

    column_selection: Optional[ColumnSelection] = None
    """Selects the latest value of a single column in a data source"""

    custom_udf: Optional[CustomUdf] = None
    """Applies a registered Unity Catalog function row-wise to source columns."""

    extra_parameters: Optional[List[FunctionExtraParameter]] = None

    function_type: Optional[FunctionFunctionType] = None

    lookup: Optional[Lookup] = None
    """Looks up an upstream Feature using entity values from other Features or the request."""

    secondary_keys: Optional[SecondaryKeys] = None
    """Selects the secondary key values an upstream Feature has stored for the request's entity."""

    def as_dict(self) -> dict:
        """Serializes the Function into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aggregation_function:
            body["aggregation_function"] = self.aggregation_function.as_dict()
        if self.column_selection:
            body["column_selection"] = self.column_selection.as_dict()
        if self.custom_udf:
            body["custom_udf"] = self.custom_udf.as_dict()
        if self.extra_parameters:
            body["extra_parameters"] = [v.as_dict() for v in self.extra_parameters]
        if self.function_type is not None:
            body["function_type"] = self.function_type.value
        if self.lookup:
            body["lookup"] = self.lookup.as_dict()
        if self.secondary_keys:
            body["secondary_keys"] = self.secondary_keys.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Function into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aggregation_function:
            body["aggregation_function"] = self.aggregation_function
        if self.column_selection:
            body["column_selection"] = self.column_selection
        if self.custom_udf:
            body["custom_udf"] = self.custom_udf
        if self.extra_parameters:
            body["extra_parameters"] = self.extra_parameters
        if self.function_type is not None:
            body["function_type"] = self.function_type
        if self.lookup:
            body["lookup"] = self.lookup
        if self.secondary_keys:
            body["secondary_keys"] = self.secondary_keys
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Function:
        """Deserializes the Function from a dictionary."""
        return cls(
            aggregation_function=_from_dict(d, "aggregation_function", AggregationFunction),
            column_selection=_from_dict(d, "column_selection", ColumnSelection),
            custom_udf=_from_dict(d, "custom_udf", CustomUdf),
            extra_parameters=_repeated_dict(d, "extra_parameters", FunctionExtraParameter),
            function_type=_enum(d, "function_type", FunctionFunctionType),
            lookup=_from_dict(d, "lookup", Lookup),
            secondary_keys=_from_dict(d, "secondary_keys", SecondaryKeys),
        )


@dataclass
class FunctionExtraParameter:
    key: str
    """The name of the parameter."""

    value: str
    """The value of the parameter."""

    def as_dict(self) -> dict:
        """Serializes the FunctionExtraParameter into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FunctionExtraParameter into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FunctionExtraParameter:
        """Deserializes the FunctionExtraParameter from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


class FunctionFunctionType(Enum):
    APPROX_COUNT_DISTINCT = "APPROX_COUNT_DISTINCT"
    APPROX_PERCENTILE = "APPROX_PERCENTILE"
    AVG = "AVG"
    COUNT = "COUNT"
    FIRST = "FIRST"
    FUNCTION_TYPE_UNSPECIFIED = "FUNCTION_TYPE_UNSPECIFIED"
    LAST = "LAST"
    MAX = "MAX"
    MIN = "MIN"
    STDDEV_POP = "STDDEV_POP"
    STDDEV_SAMP = "STDDEV_SAMP"
    SUM = "SUM"
    VAR_POP = "VAR_POP"
    VAR_SAMP = "VAR_SAMP"


@dataclass
class GetExperimentByNameResponse:
    experiment: Optional[Experiment] = None
    """Experiment details."""

    def as_dict(self) -> dict:
        """Serializes the GetExperimentByNameResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.experiment:
            body["experiment"] = self.experiment.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetExperimentByNameResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.experiment:
            body["experiment"] = self.experiment
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetExperimentByNameResponse:
        """Deserializes the GetExperimentByNameResponse from a dictionary."""
        return cls(experiment=_from_dict(d, "experiment", Experiment))


@dataclass
class GetExperimentPermissionLevelsResponse:
    permission_levels: Optional[List[ExperimentPermissionsDescription]] = None
    """Specific permission levels"""

    def as_dict(self) -> dict:
        """Serializes the GetExperimentPermissionLevelsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.permission_levels:
            body["permission_levels"] = [v.as_dict() for v in self.permission_levels]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetExperimentPermissionLevelsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.permission_levels:
            body["permission_levels"] = self.permission_levels
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetExperimentPermissionLevelsResponse:
        """Deserializes the GetExperimentPermissionLevelsResponse from a dictionary."""
        return cls(permission_levels=_repeated_dict(d, "permission_levels", ExperimentPermissionsDescription))


@dataclass
class GetExperimentResponse:
    experiment: Optional[Experiment] = None
    """Experiment details."""

    def as_dict(self) -> dict:
        """Serializes the GetExperimentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.experiment:
            body["experiment"] = self.experiment.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetExperimentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.experiment:
            body["experiment"] = self.experiment
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetExperimentResponse:
        """Deserializes the GetExperimentResponse from a dictionary."""
        return cls(experiment=_from_dict(d, "experiment", Experiment))


@dataclass
class GetLatestVersionsResponse:
    model_versions: Optional[List[ModelVersion]] = None
    """Latest version models for each requests stage. Only return models with current ``READY`` status.
    If no ``stages`` provided, returns the latest version for each stage, including ``"None"``."""

    def as_dict(self) -> dict:
        """Serializes the GetLatestVersionsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model_versions:
            body["model_versions"] = [v.as_dict() for v in self.model_versions]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetLatestVersionsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model_versions:
            body["model_versions"] = self.model_versions
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetLatestVersionsResponse:
        """Deserializes the GetLatestVersionsResponse from a dictionary."""
        return cls(model_versions=_repeated_dict(d, "model_versions", ModelVersion))


@dataclass
class GetLoggedModelResponse:
    model: Optional[LoggedModel] = None
    """The retrieved logged model."""

    def as_dict(self) -> dict:
        """Serializes the GetLoggedModelResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model:
            body["model"] = self.model.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetLoggedModelResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model:
            body["model"] = self.model
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetLoggedModelResponse:
        """Deserializes the GetLoggedModelResponse from a dictionary."""
        return cls(model=_from_dict(d, "model", LoggedModel))


@dataclass
class GetMetricHistoryResponse:
    metrics: Optional[List[Metric]] = None
    """All logged values for this metric if ``max_results`` is not specified in the request or if the
    total count of metrics returned is less than the service level pagination threshold. Otherwise,
    this is one page of results."""

    next_page_token: Optional[str] = None
    """A token that can be used to issue a query for the next page of metric history values. A missing
    token indicates that no additional metrics are available to fetch."""

    def as_dict(self) -> dict:
        """Serializes the GetMetricHistoryResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metrics:
            body["metrics"] = [v.as_dict() for v in self.metrics]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetMetricHistoryResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metrics:
            body["metrics"] = self.metrics
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetMetricHistoryResponse:
        """Deserializes the GetMetricHistoryResponse from a dictionary."""
        return cls(metrics=_repeated_dict(d, "metrics", Metric), next_page_token=d.get("next_page_token", None))


@dataclass
class GetModelResponse:
    registered_model_databricks: Optional[ModelDatabricks] = None

    def as_dict(self) -> dict:
        """Serializes the GetModelResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.registered_model_databricks:
            body["registered_model_databricks"] = self.registered_model_databricks.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetModelResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.registered_model_databricks:
            body["registered_model_databricks"] = self.registered_model_databricks
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetModelResponse:
        """Deserializes the GetModelResponse from a dictionary."""
        return cls(registered_model_databricks=_from_dict(d, "registered_model_databricks", ModelDatabricks))


@dataclass
class GetModelVersionDownloadUriResponse:
    artifact_uri: Optional[str] = None
    """URI corresponding to where artifacts for this model version are stored."""

    def as_dict(self) -> dict:
        """Serializes the GetModelVersionDownloadUriResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.artifact_uri is not None:
            body["artifact_uri"] = self.artifact_uri
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetModelVersionDownloadUriResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.artifact_uri is not None:
            body["artifact_uri"] = self.artifact_uri
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetModelVersionDownloadUriResponse:
        """Deserializes the GetModelVersionDownloadUriResponse from a dictionary."""
        return cls(artifact_uri=d.get("artifact_uri", None))


@dataclass
class GetModelVersionResponse:
    model_version: Optional[ModelVersion] = None

    def as_dict(self) -> dict:
        """Serializes the GetModelVersionResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model_version:
            body["model_version"] = self.model_version.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetModelVersionResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model_version:
            body["model_version"] = self.model_version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetModelVersionResponse:
        """Deserializes the GetModelVersionResponse from a dictionary."""
        return cls(model_version=_from_dict(d, "model_version", ModelVersion))


@dataclass
class GetRegisteredModelPermissionLevelsResponse:
    permission_levels: Optional[List[RegisteredModelPermissionsDescription]] = None
    """Specific permission levels"""

    def as_dict(self) -> dict:
        """Serializes the GetRegisteredModelPermissionLevelsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.permission_levels:
            body["permission_levels"] = [v.as_dict() for v in self.permission_levels]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetRegisteredModelPermissionLevelsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.permission_levels:
            body["permission_levels"] = self.permission_levels
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetRegisteredModelPermissionLevelsResponse:
        """Deserializes the GetRegisteredModelPermissionLevelsResponse from a dictionary."""
        return cls(permission_levels=_repeated_dict(d, "permission_levels", RegisteredModelPermissionsDescription))


@dataclass
class GetRunResponse:
    run: Optional[Run] = None
    """Run metadata (name, start time, etc) and data (metrics, params, and tags)."""

    def as_dict(self) -> dict:
        """Serializes the GetRunResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.run:
            body["run"] = self.run.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetRunResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.run:
            body["run"] = self.run
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetRunResponse:
        """Deserializes the GetRunResponse from a dictionary."""
        return cls(run=_from_dict(d, "run", Run))


@dataclass
class HttpUrlSpec:
    url: str
    """External HTTPS URL called on event trigger (by using a POST request)."""

    authorization: Optional[str] = None
    """Value of the authorization header that should be sent in the request sent by the wehbook. It
    should be of the form ``"<auth type> <credentials>"``. If set to an empty string, no
    authorization header will be included in the request."""

    enable_ssl_verification: Optional[bool] = None
    """Enable/disable SSL certificate validation. Default is true. For self-signed certificates, this
    field must be false AND the destination server must disable certificate validation as well. For
    security purposes, it is encouraged to perform secret validation with the HMAC-encoded portion
    of the payload and acknowledge the risk associated with disabling hostname validation whereby it
    becomes more likely that requests can be maliciously routed to an unintended host."""

    secret: Optional[str] = None
    """Shared secret required for HMAC encoding payload. The HMAC-encoded payload will be sent in the
    header as: { "X-Databricks-Signature": $encoded_payload }."""

    def as_dict(self) -> dict:
        """Serializes the HttpUrlSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.authorization is not None:
            body["authorization"] = self.authorization
        if self.enable_ssl_verification is not None:
            body["enable_ssl_verification"] = self.enable_ssl_verification
        if self.secret is not None:
            body["secret"] = self.secret
        if self.url is not None:
            body["url"] = self.url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the HttpUrlSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.authorization is not None:
            body["authorization"] = self.authorization
        if self.enable_ssl_verification is not None:
            body["enable_ssl_verification"] = self.enable_ssl_verification
        if self.secret is not None:
            body["secret"] = self.secret
        if self.url is not None:
            body["url"] = self.url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> HttpUrlSpec:
        """Deserializes the HttpUrlSpec from a dictionary."""
        return cls(
            authorization=d.get("authorization", None),
            enable_ssl_verification=d.get("enable_ssl_verification", None),
            secret=d.get("secret", None),
            url=d.get("url", None),
        )


@dataclass
class HttpUrlSpecWithoutSecret:
    enable_ssl_verification: Optional[bool] = None
    """Enable/disable SSL certificate validation. Default is true. For self-signed certificates, this
    field must be false AND the destination server must disable certificate validation as well. For
    security purposes, it is encouraged to perform secret validation with the HMAC-encoded portion
    of the payload and acknowledge the risk associated with disabling hostname validation whereby it
    becomes more likely that requests can be maliciously routed to an unintended host."""

    url: Optional[str] = None
    """External HTTPS URL called on event trigger (by using a POST request)."""

    def as_dict(self) -> dict:
        """Serializes the HttpUrlSpecWithoutSecret into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.enable_ssl_verification is not None:
            body["enable_ssl_verification"] = self.enable_ssl_verification
        if self.url is not None:
            body["url"] = self.url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the HttpUrlSpecWithoutSecret into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.enable_ssl_verification is not None:
            body["enable_ssl_verification"] = self.enable_ssl_verification
        if self.url is not None:
            body["url"] = self.url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> HttpUrlSpecWithoutSecret:
        """Deserializes the HttpUrlSpecWithoutSecret from a dictionary."""
        return cls(enable_ssl_verification=d.get("enable_ssl_verification", None), url=d.get("url", None))


@dataclass
class IcebergTableSource:
    """A Unity Catalog managed or foreign Iceberg table, in Iceberg v2 or v3 format. Table identity,
    format, schema, and permissions are resolved through Unity Catalog."""

    full_name: str
    """Full three-part name of the source table. May be omitted on reads when inaccessible."""

    dataframe_schema: Optional[str] = None
    """Schema of the resulting dataframe after transformations, in Spark StructType JSON format (from
    df.schema.json()). Required if transformation_sql is specified. Example:
    {"type":"struct","fields":[{"name":"col_a","type":"integer","nullable":true,"metadata":{}},{"name":"col_c","type":"integer","nullable":true,"metadata":{}}]}"""

    date_partition: Optional[DatePartition] = None
    """Optional date or ingestion-time pruning configuration. Exact event-time filters still apply.
    Partition/event-time skew must be within the source's settling delay."""

    filter_condition: Optional[str] = None
    """A single WHERE clause to filter the Iceberg table before applying transformations. The predicate
    is evaluated for each row."""

    transformation_sql: Optional[str] = None
    """A single SQL SELECT expression applied after filter_condition. The expression must contain all
    required columns (e.g., "*, col_a + col_b AS col_c"). If transformation_sql is not provided, all
    columns of the Iceberg table are present in the DataSource dataframe."""

    def as_dict(self) -> dict:
        """Serializes the IcebergTableSource into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dataframe_schema is not None:
            body["dataframe_schema"] = self.dataframe_schema
        if self.date_partition:
            body["date_partition"] = self.date_partition.as_dict()
        if self.filter_condition is not None:
            body["filter_condition"] = self.filter_condition
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.transformation_sql is not None:
            body["transformation_sql"] = self.transformation_sql
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IcebergTableSource into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dataframe_schema is not None:
            body["dataframe_schema"] = self.dataframe_schema
        if self.date_partition:
            body["date_partition"] = self.date_partition
        if self.filter_condition is not None:
            body["filter_condition"] = self.filter_condition
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.transformation_sql is not None:
            body["transformation_sql"] = self.transformation_sql
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IcebergTableSource:
        """Deserializes the IcebergTableSource from a dictionary."""
        return cls(
            dataframe_schema=d.get("dataframe_schema", None),
            date_partition=_from_dict(d, "date_partition", DatePartition),
            filter_condition=d.get("filter_condition", None),
            full_name=d.get("full_name", None),
            transformation_sql=d.get("transformation_sql", None),
        )


@dataclass
class IngestionConfig:
    """Configuration for the Databricks-managed ingestion pipeline. Groups the ingestion destination
    (required) and optional backfill source."""

    ingestion_destination: IngestionDestination
    """Destination for the Databricks-managed Delta table that holds an offline copy of the streaming
    data for querying and training. This table contains both 1) forward-filled data from the Stream
    and 2) backfilled data from the BackfillSource (if provided). This table is created and managed
    by Databricks and is deleted when the Stream is deleted."""

    backfill_job_id: Optional[int] = None
    """The ID of the Databricks Job that performs the historical backfill of the ingestion Delta table."""

    backfill_source: Optional[BackfillSource] = None
    """A user-provided source for backfilling data. Historical data is used when creating a training
    set from streaming features linked to this Stream. The backfill data stored in this location
    will be copied into the ingestion table for offline querying and training. The schema for this
    source must match exactly that of the key and payload schemas specified for this Stream, except
    that it may omit any columns listed in excluded_columns."""

    budget_policy_id: Optional[str] = None
    """The ID of the budget policy used to attribute the serverless compute cost of this stream's
    managed ingestion. If not specified, a default budget policy may be applied."""

    deduplication_columns: Optional[List[str]] = None
    """Column paths used to identify duplicate rows during ingestion; only one row per distinct
    combination of these values is kept. Use dot notation for nested fields (e.g.
    ``value.user_id``). Empty list means every column is compared."""

    ingestion_job_id: Optional[int] = None
    """The ID of the Databricks Job that performs the forward-fill ingestion."""

    ingestion_pipeline_id: Optional[str] = None
    """The ID of the SDP pipeline that continuously copies new events from the streaming source into
    the ingestion Delta table."""

    tags: Optional[Dict[str, str]] = None
    """Custom tags to associate with this stream's managed ingestion. They are applied to the ingestion
    pipeline and its forward-fill and backfill jobs, and forwarded to the underlying compute as
    cluster tags, so ingestion cost can be attributed in the billing system tables. These tags apply
    only to the managed ingestion compute; they are not applied to the Stream entity itself, and are
    distinct from any Unity Catalog tags on the Stream. A maximum of 25 tags is supported; keys and
    values are subject to the same limitations as cluster tags."""

    def as_dict(self) -> dict:
        """Serializes the IngestionConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.backfill_job_id is not None:
            body["backfill_job_id"] = self.backfill_job_id
        if self.backfill_source:
            body["backfill_source"] = self.backfill_source.as_dict()
        if self.budget_policy_id is not None:
            body["budget_policy_id"] = self.budget_policy_id
        if self.deduplication_columns:
            body["deduplication_columns"] = [v for v in self.deduplication_columns]
        if self.ingestion_destination:
            body["ingestion_destination"] = self.ingestion_destination.as_dict()
        if self.ingestion_job_id is not None:
            body["ingestion_job_id"] = self.ingestion_job_id
        if self.ingestion_pipeline_id is not None:
            body["ingestion_pipeline_id"] = self.ingestion_pipeline_id
        if self.tags:
            body["tags"] = self.tags
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IngestionConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.backfill_job_id is not None:
            body["backfill_job_id"] = self.backfill_job_id
        if self.backfill_source:
            body["backfill_source"] = self.backfill_source
        if self.budget_policy_id is not None:
            body["budget_policy_id"] = self.budget_policy_id
        if self.deduplication_columns:
            body["deduplication_columns"] = self.deduplication_columns
        if self.ingestion_destination:
            body["ingestion_destination"] = self.ingestion_destination
        if self.ingestion_job_id is not None:
            body["ingestion_job_id"] = self.ingestion_job_id
        if self.ingestion_pipeline_id is not None:
            body["ingestion_pipeline_id"] = self.ingestion_pipeline_id
        if self.tags:
            body["tags"] = self.tags
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IngestionConfig:
        """Deserializes the IngestionConfig from a dictionary."""
        return cls(
            backfill_job_id=_int64(d, "backfill_job_id"),
            backfill_source=_from_dict(d, "backfill_source", BackfillSource),
            budget_policy_id=d.get("budget_policy_id", None),
            deduplication_columns=d.get("deduplication_columns", None),
            ingestion_destination=_from_dict(d, "ingestion_destination", IngestionDestination),
            ingestion_job_id=_int64(d, "ingestion_job_id"),
            ingestion_pipeline_id=d.get("ingestion_pipeline_id", None),
            tags=d.get("tags", None),
        )


@dataclass
class IngestionDestination:
    """Destination for the Databricks-managed Delta table that holds an offline copy of the streaming
    data for querying and training."""

    delta_table_name: Optional[str] = None
    """The full three-part name (catalog, schema, name) of the Delta table to be created for ingestion."""

    view_name: Optional[str] = None
    """The full three-part name (catalog, schema, name) of an existing view to use instead of creating
    a Delta table. The view is dropped when the Stream is deleted."""

    def as_dict(self) -> dict:
        """Serializes the IngestionDestination into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.delta_table_name is not None:
            body["delta_table_name"] = self.delta_table_name
        if self.view_name is not None:
            body["view_name"] = self.view_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IngestionDestination into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.delta_table_name is not None:
            body["delta_table_name"] = self.delta_table_name
        if self.view_name is not None:
            body["view_name"] = self.view_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IngestionDestination:
        """Deserializes the IngestionDestination from a dictionary."""
        return cls(delta_table_name=d.get("delta_table_name", None), view_name=d.get("view_name", None))


@dataclass
class InputBinding:
    """Binds a single UC function parameter to a source column."""

    parameter: str
    """Name of the UC function parameter."""

    column: str
    """Source column whose value is passed for this parameter at execution time."""

    def as_dict(self) -> dict:
        """Serializes the InputBinding into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.column is not None:
            body["column"] = self.column
        if self.parameter is not None:
            body["parameter"] = self.parameter
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the InputBinding into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.column is not None:
            body["column"] = self.column
        if self.parameter is not None:
            body["parameter"] = self.parameter
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> InputBinding:
        """Deserializes the InputBinding from a dictionary."""
        return cls(column=d.get("column", None), parameter=d.get("parameter", None))


@dataclass
class InputReference:
    """The input that supplies a value. A value from the request comes from a Feature whose source is a
    RequestSource."""

    feature: Optional[FeatureReference] = None
    """Specifies another Feature whose output supplies the value."""

    def as_dict(self) -> dict:
        """Serializes the InputReference into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.feature:
            body["feature"] = self.feature.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the InputReference into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.feature:
            body["feature"] = self.feature
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> InputReference:
        """Deserializes the InputReference from a dictionary."""
        return cls(feature=_from_dict(d, "feature", FeatureReference))


@dataclass
class InputTag:
    """Tag for a dataset input."""

    key: str
    """The tag key."""

    value: str
    """The tag value."""

    def as_dict(self) -> dict:
        """Serializes the InputTag into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the InputTag into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> InputTag:
        """Deserializes the InputTag from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


@dataclass
class Issue:
    """A quality or operational problem found in an experiment's traces."""

    title: str
    """Non-empty, at most 250 UTF-8 bytes."""

    severity: IssueSeverity
    """Cannot be cleared: an Issue without a severity would match no severity filter."""

    categories: Optional[List[str]] = None
    """At most 10 values of at most 64 UTF-8 bytes each, unique case-insensitively. Leading and
    trailing whitespace is trimmed."""

    create_time: Optional[Timestamp] = None
    """When the Issue was created."""

    created_by: Optional[str] = None
    """The email of the user whose request created the Issue. source_type tells whether issue detection
    created it."""

    description: Optional[str] = None
    """Markdown, at most 32 KiB."""

    issue_id: Optional[str] = None
    """The last segment of ``name``. Issue assessments on traces reference the Issue by this ID."""

    last_seen_time: Optional[Timestamp] = None
    """The request time of the latest trace the Issue affects. Required, and can't be cleared, unless
    source_type is MANUAL. A MANUAL Issue without one returns its create_time."""

    last_updated_by: Optional[str] = None
    """The email of the user whose request last updated the Issue."""

    metadata: Optional[Dict[str, str]] = None
    """Additional details about the Issue, such as how issue detection observed it. Not a stable
    contract: keys and values can change without notice, so clients must tolerate unknown and
    missing keys. At most 20 entries, with keys of at most 64 UTF-8 bytes. Values are at most 256
    UTF-8 bytes, except recent_affected_trace_ids (4 KiB) and suggested_fix (16 KiB)."""

    name: Optional[str] = None
    """The Issue's resource name, as ``experiments/{experiment}/issues/{issue}``, where
    ``{experiment}`` is the experiment ID and ``{issue}`` is the Issue ID: ``iss-`` followed by 32
    lowercase hex digits. For example,
    ``experiments/1234567890/issues/iss-0123456789abcdef0123456789abcdef``."""

    source_id: Optional[str] = None
    """Set once at create. For ADHOC_RUN and SCHEDULED_RUN, the ID of the issue detection run in the
    same experiment that created the Issue. Absent for MANUAL."""

    source_type: Optional[IssueSourceType] = None
    """Set once at create. Defaults to MANUAL."""

    status: Optional[IssueStatus] = None
    """Defaults to PENDING on create, and can't be cleared."""

    tags: Optional[Dict[str, str]] = None
    """Caller-owned; the server never writes system values here. At most 10 entries. Keys match
    ^[A-Za-z0-9_.:/-]+$ and are at most 128 UTF-8 bytes; values are at most 256 UTF-8 bytes."""

    update_time: Optional[Timestamp] = None
    """When the Issue was last updated."""

    def as_dict(self) -> dict:
        """Serializes the Issue into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.categories:
            body["categories"] = [v for v in self.categories]
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.description is not None:
            body["description"] = self.description
        if self.issue_id is not None:
            body["issue_id"] = self.issue_id
        if self.last_seen_time is not None:
            body["last_seen_time"] = self.last_seen_time.ToJsonString()
        if self.last_updated_by is not None:
            body["last_updated_by"] = self.last_updated_by
        if self.metadata:
            body["metadata"] = self.metadata
        if self.name is not None:
            body["name"] = self.name
        if self.severity is not None:
            body["severity"] = self.severity.value
        if self.source_id is not None:
            body["source_id"] = self.source_id
        if self.source_type is not None:
            body["source_type"] = self.source_type.value
        if self.status is not None:
            body["status"] = self.status.value
        if self.tags:
            body["tags"] = self.tags
        if self.title is not None:
            body["title"] = self.title
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Issue into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.categories:
            body["categories"] = self.categories
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.description is not None:
            body["description"] = self.description
        if self.issue_id is not None:
            body["issue_id"] = self.issue_id
        if self.last_seen_time is not None:
            body["last_seen_time"] = self.last_seen_time
        if self.last_updated_by is not None:
            body["last_updated_by"] = self.last_updated_by
        if self.metadata:
            body["metadata"] = self.metadata
        if self.name is not None:
            body["name"] = self.name
        if self.severity is not None:
            body["severity"] = self.severity
        if self.source_id is not None:
            body["source_id"] = self.source_id
        if self.source_type is not None:
            body["source_type"] = self.source_type
        if self.status is not None:
            body["status"] = self.status
        if self.tags:
            body["tags"] = self.tags
        if self.title is not None:
            body["title"] = self.title
        if self.update_time is not None:
            body["update_time"] = self.update_time
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Issue:
        """Deserializes the Issue from a dictionary."""
        return cls(
            categories=d.get("categories", None),
            create_time=_timestamp(d, "create_time"),
            created_by=d.get("created_by", None),
            description=d.get("description", None),
            issue_id=d.get("issue_id", None),
            last_seen_time=_timestamp(d, "last_seen_time"),
            last_updated_by=d.get("last_updated_by", None),
            metadata=d.get("metadata", None),
            name=d.get("name", None),
            severity=_enum(d, "severity", IssueSeverity),
            source_id=d.get("source_id", None),
            source_type=_enum(d, "source_type", IssueSourceType),
            status=_enum(d, "status", IssueStatus),
            tags=d.get("tags", None),
            title=d.get("title", None),
            update_time=_timestamp(d, "update_time"),
        )


@dataclass
class IssueDetectionRun:
    """An issue detection run, which a Genie Code agent carries out as a Jobs run."""

    end_time: Optional[Timestamp] = None
    """The time the run ended. It is set once the run is SUCCEEDED, FAILED or CANCELED."""

    error_message: Optional[str] = None
    """The reason the run FAILED. It is unset otherwise."""

    job_run_id: Optional[str] = None
    """The run's Jobs run ID. The Issues the run files have source_type ADHOC_RUN and source_id
    ``jobs:<job_run_id>``."""

    name: Optional[str] = None
    """The run's resource name, as ``experiments/{experiment}/issue-detection-runs/{job_run_id}``,
    where ``{experiment}`` is the experiment ID and ``{job_run_id}`` is the run's Jobs run ID. For
    example, ``experiments/1234567890/issue-detection-runs/987654321``."""

    start_time: Optional[Timestamp] = None
    """The time the run started, which can be before its agent begins analyzing traces."""

    state: Optional[IssueDetectionRunState] = None
    """The run's current state."""

    def as_dict(self) -> dict:
        """Serializes the IssueDetectionRun into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.end_time is not None:
            body["end_time"] = self.end_time.ToJsonString()
        if self.error_message is not None:
            body["error_message"] = self.error_message
        if self.job_run_id is not None:
            body["job_run_id"] = self.job_run_id
        if self.name is not None:
            body["name"] = self.name
        if self.start_time is not None:
            body["start_time"] = self.start_time.ToJsonString()
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IssueDetectionRun into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.end_time is not None:
            body["end_time"] = self.end_time
        if self.error_message is not None:
            body["error_message"] = self.error_message
        if self.job_run_id is not None:
            body["job_run_id"] = self.job_run_id
        if self.name is not None:
            body["name"] = self.name
        if self.start_time is not None:
            body["start_time"] = self.start_time
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IssueDetectionRun:
        """Deserializes the IssueDetectionRun from a dictionary."""
        return cls(
            end_time=_timestamp(d, "end_time"),
            error_message=d.get("error_message", None),
            job_run_id=d.get("job_run_id", None),
            name=d.get("name", None),
            start_time=_timestamp(d, "start_time"),
            state=_enum(d, "state", IssueDetectionRunState),
        )


class IssueDetectionRunState(Enum):
    """The state of an issue detection run. The names follow MLflow's job statuses."""

    ISSUE_DETECTION_RUN_STATE_CANCELED = "ISSUE_DETECTION_RUN_STATE_CANCELED"
    ISSUE_DETECTION_RUN_STATE_FAILED = "ISSUE_DETECTION_RUN_STATE_FAILED"
    ISSUE_DETECTION_RUN_STATE_RUNNING = "ISSUE_DETECTION_RUN_STATE_RUNNING"
    ISSUE_DETECTION_RUN_STATE_SUCCEEDED = "ISSUE_DETECTION_RUN_STATE_SUCCEEDED"


class IssueSeverity(Enum):
    """How serious an Issue is, ordered LOW < MEDIUM < HIGH."""

    HIGH = "HIGH"
    LOW = "LOW"
    MEDIUM = "MEDIUM"


class IssueSortKey(Enum):
    """The field that search results are ordered by. SEVERITY breaks ties by last_seen_time, in the
    same direction. Results are grouped by status first (PENDING, RESOLVED, then REJECTED, whatever
    the sort_order), and remaining ties are broken by issue ID, so paging is stable."""

    CREATE_TIME = "CREATE_TIME"
    LAST_SEEN_TIME = "LAST_SEEN_TIME"
    SEVERITY = "SEVERITY"
    UPDATE_TIME = "UPDATE_TIME"


class IssueSourceType(Enum):
    """What created an Issue: ADHOC_RUN, an issue detection run started on demand; SCHEDULED_RUN, one
    started by a schedule; SINGLE_TRACE_ANALYSIS, an analysis of a single trace; or MANUAL, a
    person."""

    ADHOC_RUN = "ADHOC_RUN"
    MANUAL = "MANUAL"
    SCHEDULED_RUN = "SCHEDULED_RUN"
    SINGLE_TRACE_ANALYSIS = "SINGLE_TRACE_ANALYSIS"


class IssueStatus(Enum):
    """The triage status of an Issue: PENDING means open and awaiting triage, RESOLVED means judged
    real and addressed, and REJECTED means judged not to be an issue."""

    PENDING = "PENDING"
    REJECTED = "REJECTED"
    RESOLVED = "RESOLVED"


@dataclass
class IssueTagFilter:
    """One predicate over Issue.tags."""

    key: str
    """Matched exactly."""

    values: Optional[List[str]] = None
    """Matched exactly, and ORed together. Empty matches any Issue carrying the key."""

    def as_dict(self) -> dict:
        """Serializes the IssueTagFilter into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.values:
            body["values"] = [v for v in self.values]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IssueTagFilter into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.values:
            body["values"] = self.values
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IssueTagFilter:
        """Deserializes the IssueTagFilter from a dictionary."""
        return cls(key=d.get("key", None), values=d.get("values", None))


class IssueView(Enum):
    """Which fields each search result includes: BASIC has every field except ``description``, and may
    omit large ``metadata`` entries; FULL has every field."""

    BASIC = "BASIC"
    FULL = "FULL"


@dataclass
class JobContext:
    job_id: Optional[int] = None
    """The job ID where this API invoked."""

    job_run_id: Optional[int] = None
    """The job run ID where this API was invoked."""

    def as_dict(self) -> dict:
        """Serializes the JobContext into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.job_id is not None:
            body["job_id"] = self.job_id
        if self.job_run_id is not None:
            body["job_run_id"] = self.job_run_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the JobContext into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.job_id is not None:
            body["job_id"] = self.job_id
        if self.job_run_id is not None:
            body["job_run_id"] = self.job_run_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> JobContext:
        """Deserializes the JobContext from a dictionary."""
        return cls(job_id=_int64(d, "job_id"), job_run_id=_int64(d, "job_run_id"))


@dataclass
class JobSpec:
    job_id: str
    """ID of the job that the webhook runs."""

    access_token: str
    """The personal access token used to authorize webhook's job runs."""

    workspace_url: Optional[str] = None
    """URL of the workspace containing the job that this webhook runs. If not specified, the job’s
    workspace URL is assumed to be the same as the workspace where the webhook is created."""

    def as_dict(self) -> dict:
        """Serializes the JobSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_token is not None:
            body["access_token"] = self.access_token
        if self.job_id is not None:
            body["job_id"] = self.job_id
        if self.workspace_url is not None:
            body["workspace_url"] = self.workspace_url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the JobSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_token is not None:
            body["access_token"] = self.access_token
        if self.job_id is not None:
            body["job_id"] = self.job_id
        if self.workspace_url is not None:
            body["workspace_url"] = self.workspace_url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> JobSpec:
        """Deserializes the JobSpec from a dictionary."""
        return cls(
            access_token=d.get("access_token", None),
            job_id=d.get("job_id", None),
            workspace_url=d.get("workspace_url", None),
        )


@dataclass
class JobSpecWithoutSecret:
    job_id: Optional[str] = None
    """ID of the job that the webhook runs."""

    workspace_url: Optional[str] = None
    """URL of the workspace containing the job that this webhook runs. If not specified, the job’s
    workspace URL is assumed to be the same as the workspace where the webhook is created."""

    def as_dict(self) -> dict:
        """Serializes the JobSpecWithoutSecret into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.job_id is not None:
            body["job_id"] = self.job_id
        if self.workspace_url is not None:
            body["workspace_url"] = self.workspace_url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the JobSpecWithoutSecret into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.job_id is not None:
            body["job_id"] = self.job_id
        if self.workspace_url is not None:
            body["workspace_url"] = self.workspace_url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> JobSpecWithoutSecret:
        """Deserializes the JobSpecWithoutSecret from a dictionary."""
        return cls(job_id=d.get("job_id", None), workspace_url=d.get("workspace_url", None))


@dataclass
class KafkaConfig:
    name: str
    """Name that uniquely identifies this Kafka config within the metastore. This will be the
    identifier used from the Feature object to reference these configs for a feature. Can be
    distinct from topic name."""

    bootstrap_servers: str
    """A comma-separated list of host/port pairs pointing to Kafka cluster."""

    subscription_mode: SubscriptionMode
    """Options to configure which Kafka topics to pull data from."""

    auth_config: AuthConfig
    """Authentication configuration for connection to topics."""

    backfill_source: Optional[BackfillSource] = None
    """A user-provided and managed source for backfilling data. Historical data is used when creating a
    training set from streaming features linked to this Kafka config. In the future, a separate
    table will be maintained by Databricks for forward filling data. The schema for this source must
    match exactly that of the key and value schemas specified for this Kafka config."""

    extra_options: Optional[Dict[str, str]] = None
    """Catch-all for miscellaneous options. Keys should be source options or Kafka consumer options
    (kafka.*)"""

    ingestion_config: Optional[IngestionConfig] = None
    """Configuration for ingesting Kafka data into a Databricks-managed Delta table."""

    key_schema: Optional[SchemaConfig] = None
    """Schema configuration for extracting message keys from topics. At least one of key_schema and
    value_schema must be provided."""

    value_schema: Optional[SchemaConfig] = None
    """Schema configuration for extracting message values from topics. At least one of key_schema and
    value_schema must be provided."""

    def as_dict(self) -> dict:
        """Serializes the KafkaConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.auth_config:
            body["auth_config"] = self.auth_config.as_dict()
        if self.backfill_source:
            body["backfill_source"] = self.backfill_source.as_dict()
        if self.bootstrap_servers is not None:
            body["bootstrap_servers"] = self.bootstrap_servers
        if self.extra_options:
            body["extra_options"] = self.extra_options
        if self.ingestion_config:
            body["ingestion_config"] = self.ingestion_config.as_dict()
        if self.key_schema:
            body["key_schema"] = self.key_schema.as_dict()
        if self.name is not None:
            body["name"] = self.name
        if self.subscription_mode:
            body["subscription_mode"] = self.subscription_mode.as_dict()
        if self.value_schema:
            body["value_schema"] = self.value_schema.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the KafkaConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.auth_config:
            body["auth_config"] = self.auth_config
        if self.backfill_source:
            body["backfill_source"] = self.backfill_source
        if self.bootstrap_servers is not None:
            body["bootstrap_servers"] = self.bootstrap_servers
        if self.extra_options:
            body["extra_options"] = self.extra_options
        if self.ingestion_config:
            body["ingestion_config"] = self.ingestion_config
        if self.key_schema:
            body["key_schema"] = self.key_schema
        if self.name is not None:
            body["name"] = self.name
        if self.subscription_mode:
            body["subscription_mode"] = self.subscription_mode
        if self.value_schema:
            body["value_schema"] = self.value_schema
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> KafkaConfig:
        """Deserializes the KafkaConfig from a dictionary."""
        return cls(
            auth_config=_from_dict(d, "auth_config", AuthConfig),
            backfill_source=_from_dict(d, "backfill_source", BackfillSource),
            bootstrap_servers=d.get("bootstrap_servers", None),
            extra_options=d.get("extra_options", None),
            ingestion_config=_from_dict(d, "ingestion_config", IngestionConfig),
            key_schema=_from_dict(d, "key_schema", SchemaConfig),
            name=d.get("name", None),
            subscription_mode=_from_dict(d, "subscription_mode", SubscriptionMode),
            value_schema=_from_dict(d, "value_schema", SchemaConfig),
        )


@dataclass
class KafkaSource:
    name: str
    """Name of the Kafka source, used to identify it. This is used to look up the corresponding
    KafkaConfig object. Can be distinct from topic name."""

    entity_column_identifiers: Optional[List[ColumnIdentifier]] = None

    filter_condition: Optional[str] = None
    """The filter condition applied to the source data before aggregation."""

    timeseries_column_identifier: Optional[ColumnIdentifier] = None

    def as_dict(self) -> dict:
        """Serializes the KafkaSource into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.entity_column_identifiers:
            body["entity_column_identifiers"] = [v.as_dict() for v in self.entity_column_identifiers]
        if self.filter_condition is not None:
            body["filter_condition"] = self.filter_condition
        if self.name is not None:
            body["name"] = self.name
        if self.timeseries_column_identifier:
            body["timeseries_column_identifier"] = self.timeseries_column_identifier.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the KafkaSource into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.entity_column_identifiers:
            body["entity_column_identifiers"] = self.entity_column_identifiers
        if self.filter_condition is not None:
            body["filter_condition"] = self.filter_condition
        if self.name is not None:
            body["name"] = self.name
        if self.timeseries_column_identifier:
            body["timeseries_column_identifier"] = self.timeseries_column_identifier
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> KafkaSource:
        """Deserializes the KafkaSource from a dictionary."""
        return cls(
            entity_column_identifiers=_repeated_dict(d, "entity_column_identifiers", ColumnIdentifier),
            filter_condition=d.get("filter_condition", None),
            name=d.get("name", None),
            timeseries_column_identifier=_from_dict(d, "timeseries_column_identifier", ColumnIdentifier),
        )


@dataclass
class KafkaStreamConfig:
    """Kafka-specific configuration for a Stream."""

    subscription_mode: KafkaSubscriptionMode
    """Options to configure which Kafka topics to pull data from."""

    extra_options: Optional[Dict[str, str]] = None
    """Optional Kafka source or consumer options, validated against a server-side allowlist at request
    time. Allowed keys:
    
    - ``maxOffsetsPerTrigger``
    - ``startingOffsets``
    - ``includeHeaders``
    - ``kafka.request.timeout.ms``
    - ``kafka.session.timeout.ms``
    - ``kafka.max.partition.fetch.bytes`` The following keys are ingestion-only and are stripped
      before being forwarded to the materialization pipeline:
    - ``maxOffsetsPerTrigger``
    - ``startingOffsets`` Auth and connection details belong on the parent Stream's
      ``connection_config``, not here."""

    def as_dict(self) -> dict:
        """Serializes the KafkaStreamConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.extra_options:
            body["extra_options"] = self.extra_options
        if self.subscription_mode:
            body["subscription_mode"] = self.subscription_mode.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the KafkaStreamConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.extra_options:
            body["extra_options"] = self.extra_options
        if self.subscription_mode:
            body["subscription_mode"] = self.subscription_mode
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> KafkaStreamConfig:
        """Deserializes the KafkaStreamConfig from a dictionary."""
        return cls(
            extra_options=d.get("extra_options", None),
            subscription_mode=_from_dict(d, "subscription_mode", KafkaSubscriptionMode),
        )


@dataclass
class KafkaSubscriptionMode:
    """Subscription mode for Kafka topic selection, matching standard Spark Structured Streaming
    options."""

    assign: Optional[str] = None
    """A JSON string that contains the specific topic-partitions to consume from. For example, for
    '{"topicA":[0,1],"topicB":[2,4]}', topicA's 0'th and 1st partitions will be consumed from."""

    subscribe: Optional[str] = None
    """A comma-separated list of Kafka topics to read from. For example, 'topicA,topicB,topicC'."""

    subscribe_pattern: Optional[str] = None
    """A regular expression matching topics to subscribe to. For example, 'topic.*' will subscribe to
    all topics starting with 'topic'."""

    def as_dict(self) -> dict:
        """Serializes the KafkaSubscriptionMode into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.assign is not None:
            body["assign"] = self.assign
        if self.subscribe is not None:
            body["subscribe"] = self.subscribe
        if self.subscribe_pattern is not None:
            body["subscribe_pattern"] = self.subscribe_pattern
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the KafkaSubscriptionMode into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.assign is not None:
            body["assign"] = self.assign
        if self.subscribe is not None:
            body["subscribe"] = self.subscribe
        if self.subscribe_pattern is not None:
            body["subscribe_pattern"] = self.subscribe_pattern
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> KafkaSubscriptionMode:
        """Deserializes the KafkaSubscriptionMode from a dictionary."""
        return cls(
            assign=d.get("assign", None),
            subscribe=d.get("subscribe", None),
            subscribe_pattern=d.get("subscribe_pattern", None),
        )


@dataclass
class KinesisStreamConfig:
    """Kinesis-specific configuration for a Stream. For the underlying connector and its source
    options, see the Databricks documentation on connecting to Amazon Kinesis
    (https://docs.databricks.com/aws/en/connect/streaming/kinesis)."""

    extra_options: Optional[Dict[str, str]] = None
    """Optional Kinesis source options, validated against a server-side allowlist at request time.
    Allowed keys:
    
    - ``consumerMode``
    - ``consumerNamePrefix``
    - ``maxFetchRate``
    - ``minFetchPeriod``
    - ``maxFetchDuration``
    - ``maxRecordsPerFetch``
    - ``shardsPerTask``
    - ``fetchBufferSize``
    - ``shardFetchInterval`` ``consumerMode`` must be ``efo`` or ``polling`` (case-insensitive).
      ``maxRecordsPerFetch`` applies only during ingestion and does not affect the materialization
      pipeline. Auth and connection details belong on the parent Stream's ``connection_config``, not
      here."""

    stream_arns: Optional[StreamArnList] = None
    """Kinesis stream ARNs to read from."""

    stream_names: Optional[StreamNameList] = None
    """Kinesis stream names to read from."""

    def as_dict(self) -> dict:
        """Serializes the KinesisStreamConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.extra_options:
            body["extra_options"] = self.extra_options
        if self.stream_arns:
            body["stream_arns"] = self.stream_arns.as_dict()
        if self.stream_names:
            body["stream_names"] = self.stream_names.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the KinesisStreamConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.extra_options:
            body["extra_options"] = self.extra_options
        if self.stream_arns:
            body["stream_arns"] = self.stream_arns
        if self.stream_names:
            body["stream_names"] = self.stream_names
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> KinesisStreamConfig:
        """Deserializes the KinesisStreamConfig from a dictionary."""
        return cls(
            extra_options=d.get("extra_options", None),
            stream_arns=_from_dict(d, "stream_arns", StreamArnList),
            stream_names=_from_dict(d, "stream_names", StreamNameList),
        )


@dataclass
class LastDistinctFunction:
    """Returns the last N distinct values, ordered by the feature's timeseries column."""

    input: str
    """The input column from which the last N distinct values are returned."""

    n: int
    """The number of distinct values to return."""

    ignore_nulls: Optional[bool] = None
    """When true, rows whose input is NULL are skipped."""

    def as_dict(self) -> dict:
        """Serializes the LastDistinctFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.ignore_nulls is not None:
            body["ignore_nulls"] = self.ignore_nulls
        if self.input is not None:
            body["input"] = self.input
        if self.n is not None:
            body["n"] = self.n
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LastDistinctFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.ignore_nulls is not None:
            body["ignore_nulls"] = self.ignore_nulls
        if self.input is not None:
            body["input"] = self.input
        if self.n is not None:
            body["n"] = self.n
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LastDistinctFunction:
        """Deserializes the LastDistinctFunction from a dictionary."""
        return cls(ignore_nulls=d.get("ignore_nulls", None), input=d.get("input", None), n=_int64(d, "n"))


@dataclass
class LastFunction:
    """Returns the last value."""

    input: str
    """The input column from which the last value is returned."""

    ignore_nulls: Optional[bool] = None
    """When true, rows whose input is NULL are skipped."""

    def as_dict(self) -> dict:
        """Serializes the LastFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.ignore_nulls is not None:
            body["ignore_nulls"] = self.ignore_nulls
        if self.input is not None:
            body["input"] = self.input
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LastFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.ignore_nulls is not None:
            body["ignore_nulls"] = self.ignore_nulls
        if self.input is not None:
            body["input"] = self.input
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LastFunction:
        """Deserializes the LastFunction from a dictionary."""
        return cls(ignore_nulls=d.get("ignore_nulls", None), input=d.get("input", None))


@dataclass
class LastNFunction:
    """Returns the last N values, ordered by the feature's timeseries column."""

    input: str
    """The input column from which the last N values are returned."""

    n: int
    """The number of values to return."""

    ignore_nulls: Optional[bool] = None
    """When true, rows whose input is NULL are skipped."""

    def as_dict(self) -> dict:
        """Serializes the LastNFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.ignore_nulls is not None:
            body["ignore_nulls"] = self.ignore_nulls
        if self.input is not None:
            body["input"] = self.input
        if self.n is not None:
            body["n"] = self.n
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LastNFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.ignore_nulls is not None:
            body["ignore_nulls"] = self.ignore_nulls
        if self.input is not None:
            body["input"] = self.input
        if self.n is not None:
            body["n"] = self.n
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LastNFunction:
        """Deserializes the LastNFunction from a dictionary."""
        return cls(ignore_nulls=d.get("ignore_nulls", None), input=d.get("input", None), n=_int64(d, "n"))


@dataclass
class LineageContext:
    """Lineage context information for tracking where an API was invoked. This will allow us to track
    lineage, which currently uses caller entity information for use across the Lineage Client and
    Observability in Lumberjack."""

    job_context: Optional[JobContext] = None
    """Job context information including job ID and run ID."""

    notebook_id: Optional[int] = None
    """The notebook ID where this API was invoked."""

    def as_dict(self) -> dict:
        """Serializes the LineageContext into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.job_context:
            body["job_context"] = self.job_context.as_dict()
        if self.notebook_id is not None:
            body["notebook_id"] = self.notebook_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LineageContext into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.job_context:
            body["job_context"] = self.job_context
        if self.notebook_id is not None:
            body["notebook_id"] = self.notebook_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LineageContext:
        """Deserializes the LineageContext from a dictionary."""
        return cls(job_context=_from_dict(d, "job_context", JobContext), notebook_id=_int64(d, "notebook_id"))


@dataclass
class LinkedFeature:
    """Feature for model version."""

    feature_name: Optional[str] = None
    """Feature name"""

    feature_table_id: Optional[str] = None
    """Feature table id"""

    feature_table_name: Optional[str] = None
    """Feature table name"""

    def as_dict(self) -> dict:
        """Serializes the LinkedFeature into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.feature_name is not None:
            body["feature_name"] = self.feature_name
        if self.feature_table_id is not None:
            body["feature_table_id"] = self.feature_table_id
        if self.feature_table_name is not None:
            body["feature_table_name"] = self.feature_table_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LinkedFeature into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.feature_name is not None:
            body["feature_name"] = self.feature_name
        if self.feature_table_id is not None:
            body["feature_table_id"] = self.feature_table_id
        if self.feature_table_name is not None:
            body["feature_table_name"] = self.feature_table_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LinkedFeature:
        """Deserializes the LinkedFeature from a dictionary."""
        return cls(
            feature_name=d.get("feature_name", None),
            feature_table_id=d.get("feature_table_id", None),
            feature_table_name=d.get("feature_table_name", None),
        )


@dataclass
class ListArtifactsResponse:
    files: Optional[List[FileInfo]] = None
    """The file location and metadata for artifacts."""

    next_page_token: Optional[str] = None
    """The token that can be used to retrieve the next page of artifact results."""

    root_uri: Optional[str] = None
    """The root artifact directory for the run."""

    def as_dict(self) -> dict:
        """Serializes the ListArtifactsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.files:
            body["files"] = [v.as_dict() for v in self.files]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.root_uri is not None:
            body["root_uri"] = self.root_uri
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListArtifactsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.files:
            body["files"] = self.files
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.root_uri is not None:
            body["root_uri"] = self.root_uri
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListArtifactsResponse:
        """Deserializes the ListArtifactsResponse from a dictionary."""
        return cls(
            files=_repeated_dict(d, "files", FileInfo),
            next_page_token=d.get("next_page_token", None),
            root_uri=d.get("root_uri", None),
        )


@dataclass
class ListExperimentsResponse:
    experiments: Optional[List[Experiment]] = None
    """Paginated Experiments beginning with the first item on the requested page."""

    next_page_token: Optional[str] = None
    """Token that can be used to retrieve the next page of experiments. Empty token means no more
    experiment is available for retrieval."""

    def as_dict(self) -> dict:
        """Serializes the ListExperimentsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.experiments:
            body["experiments"] = [v.as_dict() for v in self.experiments]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListExperimentsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.experiments:
            body["experiments"] = self.experiments
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListExperimentsResponse:
        """Deserializes the ListExperimentsResponse from a dictionary."""
        return cls(
            experiments=_repeated_dict(d, "experiments", Experiment), next_page_token=d.get("next_page_token", None)
        )


@dataclass
class ListFeatureTagsResponse:
    """Response message for ListFeatureTag."""

    feature_tags: Optional[List[FeatureTag]] = None

    next_page_token: Optional[str] = None
    """Pagination token to request the next page of results for this query."""

    def as_dict(self) -> dict:
        """Serializes the ListFeatureTagsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.feature_tags:
            body["feature_tags"] = [v.as_dict() for v in self.feature_tags]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListFeatureTagsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.feature_tags:
            body["feature_tags"] = self.feature_tags
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListFeatureTagsResponse:
        """Deserializes the ListFeatureTagsResponse from a dictionary."""
        return cls(
            feature_tags=_repeated_dict(d, "feature_tags", FeatureTag), next_page_token=d.get("next_page_token", None)
        )


@dataclass
class ListFeaturesResponse:
    features: Optional[List[Feature]] = None
    """List of features."""

    next_page_token: Optional[str] = None
    """Pagination token to request the next page of results for this query."""

    def as_dict(self) -> dict:
        """Serializes the ListFeaturesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.features:
            body["features"] = [v.as_dict() for v in self.features]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListFeaturesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.features:
            body["features"] = self.features
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListFeaturesResponse:
        """Deserializes the ListFeaturesResponse from a dictionary."""
        return cls(features=_repeated_dict(d, "features", Feature), next_page_token=d.get("next_page_token", None))


@dataclass
class ListKafkaConfigsResponse:
    kafka_configs: List[KafkaConfig]
    """List of Kafka configs. Schemas are not included in the response."""

    next_page_token: Optional[str] = None
    """Pagination token to request the next page of results for this query."""

    def as_dict(self) -> dict:
        """Serializes the ListKafkaConfigsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.kafka_configs:
            body["kafka_configs"] = [v.as_dict() for v in self.kafka_configs]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListKafkaConfigsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.kafka_configs:
            body["kafka_configs"] = self.kafka_configs
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListKafkaConfigsResponse:
        """Deserializes the ListKafkaConfigsResponse from a dictionary."""
        return cls(
            kafka_configs=_repeated_dict(d, "kafka_configs", KafkaConfig),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class ListMaterializedFeaturesResponse:
    materialized_features: Optional[List[MaterializedFeature]] = None
    """List of materialized features."""

    next_page_token: Optional[str] = None
    """Pagination token to request the next page of results for this query."""

    def as_dict(self) -> dict:
        """Serializes the ListMaterializedFeaturesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.materialized_features:
            body["materialized_features"] = [v.as_dict() for v in self.materialized_features]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListMaterializedFeaturesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.materialized_features:
            body["materialized_features"] = self.materialized_features
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListMaterializedFeaturesResponse:
        """Deserializes the ListMaterializedFeaturesResponse from a dictionary."""
        return cls(
            materialized_features=_repeated_dict(d, "materialized_features", MaterializedFeature),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class ListModelsResponse:
    next_page_token: Optional[str] = None
    """Pagination token to request next page of models for the same query."""

    registered_models: Optional[List[Model]] = None

    def as_dict(self) -> dict:
        """Serializes the ListModelsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.registered_models:
            body["registered_models"] = [v.as_dict() for v in self.registered_models]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListModelsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.registered_models:
            body["registered_models"] = self.registered_models
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListModelsResponse:
        """Deserializes the ListModelsResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            registered_models=_repeated_dict(d, "registered_models", Model),
        )


@dataclass
class ListOnlineStoresResponse:
    next_page_token: Optional[str] = None
    """Pagination token to request the next page of results for this query."""

    online_stores: Optional[List[OnlineStore]] = None
    """List of online stores."""

    def as_dict(self) -> dict:
        """Serializes the ListOnlineStoresResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.online_stores:
            body["online_stores"] = [v.as_dict() for v in self.online_stores]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListOnlineStoresResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.online_stores:
            body["online_stores"] = self.online_stores
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListOnlineStoresResponse:
        """Deserializes the ListOnlineStoresResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            online_stores=_repeated_dict(d, "online_stores", OnlineStore),
        )


@dataclass
class ListRegistryWebhooks:
    next_page_token: Optional[str] = None
    """Token that can be used to retrieve the next page of artifact results"""

    webhooks: Optional[List[RegistryWebhook]] = None
    """Array of registry webhooks."""

    def as_dict(self) -> dict:
        """Serializes the ListRegistryWebhooks into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.webhooks:
            body["webhooks"] = [v.as_dict() for v in self.webhooks]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListRegistryWebhooks into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.webhooks:
            body["webhooks"] = self.webhooks
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListRegistryWebhooks:
        """Deserializes the ListRegistryWebhooks from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None), webhooks=_repeated_dict(d, "webhooks", RegistryWebhook)
        )


@dataclass
class ListStreamsResponse:
    """Response to a ListStreamsRequest.

    NOTE: Results are post-filtered by access permission on each stream's ingestion table. This
    means:

    - Returned results may be fewer than page_size (including zero)
    - Page token points to next unfiltered batch, not next filtered batch, and may point to an item
      that will be filtered out Callers should paginate until next_page_token is empty to retrieve
      all accessible streams."""

    next_page_token: Optional[str] = None
    """Pagination token to request the next page of results for this query."""

    streams: Optional[List[Stream]] = None
    """List of Streams."""

    def as_dict(self) -> dict:
        """Serializes the ListStreamsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.streams:
            body["streams"] = [v.as_dict() for v in self.streams]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListStreamsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.streams:
            body["streams"] = self.streams
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListStreamsResponse:
        """Deserializes the ListStreamsResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), streams=_repeated_dict(d, "streams", Stream))


@dataclass
class ListTransitionRequestsResponse:
    requests: Optional[List[Activity]] = None
    """Array of open transition requests."""

    def as_dict(self) -> dict:
        """Serializes the ListTransitionRequestsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.requests:
            body["requests"] = [v.as_dict() for v in self.requests]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListTransitionRequestsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.requests:
            body["requests"] = self.requests
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListTransitionRequestsResponse:
        """Deserializes the ListTransitionRequestsResponse from a dictionary."""
        return cls(requests=_repeated_dict(d, "requests", Activity))


@dataclass
class LogBatchResponse:
    def as_dict(self) -> dict:
        """Serializes the LogBatchResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LogBatchResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LogBatchResponse:
        """Deserializes the LogBatchResponse from a dictionary."""
        return cls()


@dataclass
class LogInputsResponse:
    def as_dict(self) -> dict:
        """Serializes the LogInputsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LogInputsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LogInputsResponse:
        """Deserializes the LogInputsResponse from a dictionary."""
        return cls()


@dataclass
class LogLoggedModelParamsRequestResponse:
    def as_dict(self) -> dict:
        """Serializes the LogLoggedModelParamsRequestResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LogLoggedModelParamsRequestResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LogLoggedModelParamsRequestResponse:
        """Deserializes the LogLoggedModelParamsRequestResponse from a dictionary."""
        return cls()


@dataclass
class LogMetricResponse:
    def as_dict(self) -> dict:
        """Serializes the LogMetricResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LogMetricResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LogMetricResponse:
        """Deserializes the LogMetricResponse from a dictionary."""
        return cls()


@dataclass
class LogModelResponse:
    def as_dict(self) -> dict:
        """Serializes the LogModelResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LogModelResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LogModelResponse:
        """Deserializes the LogModelResponse from a dictionary."""
        return cls()


@dataclass
class LogOutputsResponse:
    def as_dict(self) -> dict:
        """Serializes the LogOutputsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LogOutputsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LogOutputsResponse:
        """Deserializes the LogOutputsResponse from a dictionary."""
        return cls()


@dataclass
class LogParamResponse:
    def as_dict(self) -> dict:
        """Serializes the LogParamResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LogParamResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LogParamResponse:
        """Deserializes the LogParamResponse from a dictionary."""
        return cls()


@dataclass
class LoggedModel:
    """A logged model message includes logged model attributes, tags, params, and linked run metrics."""

    data: Optional[LoggedModelData] = None
    """The params and metrics attached to the logged model."""

    info: Optional[LoggedModelInfo] = None
    """The logged model attributes such as model ID, status, tags, etc."""

    def as_dict(self) -> dict:
        """Serializes the LoggedModel into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.data:
            body["data"] = self.data.as_dict()
        if self.info:
            body["info"] = self.info.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LoggedModel into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.data:
            body["data"] = self.data
        if self.info:
            body["info"] = self.info
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LoggedModel:
        """Deserializes the LoggedModel from a dictionary."""
        return cls(data=_from_dict(d, "data", LoggedModelData), info=_from_dict(d, "info", LoggedModelInfo))


@dataclass
class LoggedModelData:
    """A LoggedModelData message includes logged model params and linked metrics."""

    metrics: Optional[List[Metric]] = None
    """Performance metrics linked to the model."""

    params: Optional[List[LoggedModelParameter]] = None
    """Immutable string key-value pairs of the model."""

    def as_dict(self) -> dict:
        """Serializes the LoggedModelData into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metrics:
            body["metrics"] = [v.as_dict() for v in self.metrics]
        if self.params:
            body["params"] = [v.as_dict() for v in self.params]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LoggedModelData into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metrics:
            body["metrics"] = self.metrics
        if self.params:
            body["params"] = self.params
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LoggedModelData:
        """Deserializes the LoggedModelData from a dictionary."""
        return cls(
            metrics=_repeated_dict(d, "metrics", Metric), params=_repeated_dict(d, "params", LoggedModelParameter)
        )


@dataclass
class LoggedModelInfo:
    """A LoggedModelInfo includes logged model attributes and tags."""

    artifact_uri: Optional[str] = None
    """The URI of the directory where model artifacts are stored."""

    creation_timestamp_ms: Optional[int] = None
    """The timestamp when the model was created in milliseconds since the UNIX epoch."""

    creator_id: Optional[int] = None
    """The ID of the user or principal that created the model."""

    experiment_id: Optional[str] = None
    """The ID of the experiment that owns the model."""

    last_updated_timestamp_ms: Optional[int] = None
    """The timestamp when the model was last updated in milliseconds since the UNIX epoch."""

    model_id: Optional[str] = None
    """The unique identifier for the logged model."""

    model_type: Optional[str] = None
    """The type of model, such as ``"Agent"``, ``"Classifier"``, ``"LLM"``."""

    name: Optional[str] = None
    """The name of the model."""

    source_run_id: Optional[str] = None
    """The ID of the run that created the model."""

    status: Optional[LoggedModelStatus] = None
    """The status of whether or not the model is ready for use."""

    status_message: Optional[str] = None
    """Details on the current model status."""

    tags: Optional[List[LoggedModelTag]] = None
    """Mutable string key-value pairs set on the model."""

    def as_dict(self) -> dict:
        """Serializes the LoggedModelInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.artifact_uri is not None:
            body["artifact_uri"] = self.artifact_uri
        if self.creation_timestamp_ms is not None:
            body["creation_timestamp_ms"] = self.creation_timestamp_ms
        if self.creator_id is not None:
            body["creator_id"] = self.creator_id
        if self.experiment_id is not None:
            body["experiment_id"] = self.experiment_id
        if self.last_updated_timestamp_ms is not None:
            body["last_updated_timestamp_ms"] = self.last_updated_timestamp_ms
        if self.model_id is not None:
            body["model_id"] = self.model_id
        if self.model_type is not None:
            body["model_type"] = self.model_type
        if self.name is not None:
            body["name"] = self.name
        if self.source_run_id is not None:
            body["source_run_id"] = self.source_run_id
        if self.status is not None:
            body["status"] = self.status.value
        if self.status_message is not None:
            body["status_message"] = self.status_message
        if self.tags:
            body["tags"] = [v.as_dict() for v in self.tags]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LoggedModelInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.artifact_uri is not None:
            body["artifact_uri"] = self.artifact_uri
        if self.creation_timestamp_ms is not None:
            body["creation_timestamp_ms"] = self.creation_timestamp_ms
        if self.creator_id is not None:
            body["creator_id"] = self.creator_id
        if self.experiment_id is not None:
            body["experiment_id"] = self.experiment_id
        if self.last_updated_timestamp_ms is not None:
            body["last_updated_timestamp_ms"] = self.last_updated_timestamp_ms
        if self.model_id is not None:
            body["model_id"] = self.model_id
        if self.model_type is not None:
            body["model_type"] = self.model_type
        if self.name is not None:
            body["name"] = self.name
        if self.source_run_id is not None:
            body["source_run_id"] = self.source_run_id
        if self.status is not None:
            body["status"] = self.status
        if self.status_message is not None:
            body["status_message"] = self.status_message
        if self.tags:
            body["tags"] = self.tags
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LoggedModelInfo:
        """Deserializes the LoggedModelInfo from a dictionary."""
        return cls(
            artifact_uri=d.get("artifact_uri", None),
            creation_timestamp_ms=_int64(d, "creation_timestamp_ms"),
            creator_id=_int64(d, "creator_id"),
            experiment_id=d.get("experiment_id", None),
            last_updated_timestamp_ms=_int64(d, "last_updated_timestamp_ms"),
            model_id=d.get("model_id", None),
            model_type=d.get("model_type", None),
            name=d.get("name", None),
            source_run_id=d.get("source_run_id", None),
            status=_enum(d, "status", LoggedModelStatus),
            status_message=d.get("status_message", None),
            tags=_repeated_dict(d, "tags", LoggedModelTag),
        )


@dataclass
class LoggedModelParameter:
    """Parameter associated with a LoggedModel."""

    key: Optional[str] = None
    """The key identifying this param."""

    value: Optional[str] = None
    """The value of this param."""

    def as_dict(self) -> dict:
        """Serializes the LoggedModelParameter into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LoggedModelParameter into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LoggedModelParameter:
        """Deserializes the LoggedModelParameter from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


class LoggedModelStatus(Enum):
    """A LoggedModelStatus enum value represents the status of a logged model."""

    LOGGED_MODEL_PENDING = "LOGGED_MODEL_PENDING"
    LOGGED_MODEL_READY = "LOGGED_MODEL_READY"
    LOGGED_MODEL_UPLOAD_FAILED = "LOGGED_MODEL_UPLOAD_FAILED"


@dataclass
class LoggedModelTag:
    """Tag for a LoggedModel."""

    key: Optional[str] = None
    """The tag key."""

    value: Optional[str] = None
    """The tag value."""

    def as_dict(self) -> dict:
        """Serializes the LoggedModelTag into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LoggedModelTag into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LoggedModelTag:
        """Deserializes the LoggedModelTag from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


@dataclass
class Lookup:
    """Looks up an upstream Feature using entity values bound from other Features or from the request.
    When a binding is an array, such as the output of a SecondaryKeys Feature, returns one value per
    position as an array aligned with that binding. The Feature's source must be a FeatureViewSource
    that includes ``feature`` and every Feature referenced in ``entities``. Currently, exactly one
    entity must be bound to a Feature: a SecondaryKeys Feature whose key has the same name as that
    entity. Its target can be ``feature`` or another Feature. Every other entity must be bound to a
    request column of the same name. Names are compared without struct prefixes, so ``user_id``
    matches ``value.user_id``. A FeatureSpec can't also look up ``feature`` with all of its entities
    supplied."""

    feature: FeatureReference
    """The upstream Feature to look up."""

    entities: List[EntityBinding]
    """One binding per entity column of the upstream Feature. Every entity column must be bound exactly
    once."""

    def as_dict(self) -> dict:
        """Serializes the Lookup into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.entities:
            body["entities"] = [v.as_dict() for v in self.entities]
        if self.feature:
            body["feature"] = self.feature.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Lookup into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.entities:
            body["entities"] = self.entities
        if self.feature:
            body["feature"] = self.feature
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Lookup:
        """Deserializes the Lookup from a dictionary."""
        return cls(
            entities=_repeated_dict(d, "entities", EntityBinding), feature=_from_dict(d, "feature", FeatureReference)
        )


@dataclass
class MaterializationDurationWarningNotification:
    """Who to notify when a materialization run takes longer than ``threshold``."""

    threshold: Duration
    """How long a run can take before the notification is sent, in whole seconds and greater than zero."""

    destination_ids: Optional[List[str]] = None
    """IDs of the notification destinations (for example Slack, Microsoft Teams, PagerDuty, or a
    generic webhook) to notify."""

    email_addresses: Optional[List[str]] = None
    """Email addresses to notify."""

    def as_dict(self) -> dict:
        """Serializes the MaterializationDurationWarningNotification into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.destination_ids:
            body["destination_ids"] = [v for v in self.destination_ids]
        if self.email_addresses:
            body["email_addresses"] = [v for v in self.email_addresses]
        if self.threshold is not None:
            body["threshold"] = self.threshold.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializationDurationWarningNotification into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.destination_ids:
            body["destination_ids"] = self.destination_ids
        if self.email_addresses:
            body["email_addresses"] = self.email_addresses
        if self.threshold is not None:
            body["threshold"] = self.threshold
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializationDurationWarningNotification:
        """Deserializes the MaterializationDurationWarningNotification from a dictionary."""
        return cls(
            destination_ids=d.get("destination_ids", None),
            email_addresses=d.get("email_addresses", None),
            threshold=_duration(d, "threshold"),
        )


@dataclass
class MaterializationFailureNotification:
    """Recipients to notify when a materialization run fails."""

    destination_ids: Optional[List[str]] = None
    """IDs of the notification destinations (for example Slack, Microsoft Teams, PagerDuty, or a
    generic webhook) to notify. Not supported for streaming materialized features."""

    email_addresses: Optional[List[str]] = None
    """Email addresses to notify."""

    def as_dict(self) -> dict:
        """Serializes the MaterializationFailureNotification into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.destination_ids:
            body["destination_ids"] = [v for v in self.destination_ids]
        if self.email_addresses:
            body["email_addresses"] = [v for v in self.email_addresses]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializationFailureNotification into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.destination_ids:
            body["destination_ids"] = self.destination_ids
        if self.email_addresses:
            body["email_addresses"] = self.email_addresses
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializationFailureNotification:
        """Deserializes the MaterializationFailureNotification from a dictionary."""
        return cls(destination_ids=d.get("destination_ids", None), email_addresses=d.get("email_addresses", None))


@dataclass
class MaterializationNotifications:
    """Notifications for the jobs and pipelines that materialize features, one field per trigger."""

    on_duration_warning: Optional[MaterializationDurationWarningNotification] = None
    """Who to notify when a run takes longer than a threshold. Not supported for streaming materialized
    features."""

    on_failure: Optional[MaterializationFailureNotification] = None
    """Who to notify when a run fails."""

    on_success: Optional[MaterializationSuccessNotification] = None
    """Who to notify when a run succeeds."""

    def as_dict(self) -> dict:
        """Serializes the MaterializationNotifications into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.on_duration_warning:
            body["on_duration_warning"] = self.on_duration_warning.as_dict()
        if self.on_failure:
            body["on_failure"] = self.on_failure.as_dict()
        if self.on_success:
            body["on_success"] = self.on_success.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializationNotifications into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.on_duration_warning:
            body["on_duration_warning"] = self.on_duration_warning
        if self.on_failure:
            body["on_failure"] = self.on_failure
        if self.on_success:
            body["on_success"] = self.on_success
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializationNotifications:
        """Deserializes the MaterializationNotifications from a dictionary."""
        return cls(
            on_duration_warning=_from_dict(d, "on_duration_warning", MaterializationDurationWarningNotification),
            on_failure=_from_dict(d, "on_failure", MaterializationFailureNotification),
            on_success=_from_dict(d, "on_success", MaterializationSuccessNotification),
        )


@dataclass
class MaterializationReadiness:
    """Readiness of a materialized feature or materialization set."""

    message: Optional[str] = None
    """Why the state is FAILED."""

    state: Optional[MaterializationReadinessState] = None
    """The readiness state."""

    def as_dict(self) -> dict:
        """Serializes the MaterializationReadiness into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.message is not None:
            body["message"] = self.message
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializationReadiness into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.message is not None:
            body["message"] = self.message
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializationReadiness:
        """Deserializes the MaterializationReadiness from a dictionary."""
        return cls(message=d.get("message", None), state=_enum(d, "state", MaterializationReadinessState))


class MaterializationReadinessState(Enum):
    """Readiness state of a materialized feature or materialization set."""

    FAILED = "FAILED"
    PENDING = "PENDING"
    READY = "READY"


@dataclass
class MaterializationRunProgress:
    """Progress of a requested run, which may materialize multiple members of the set."""

    error: Optional[DatabricksServiceExceptionWithDetailsProto] = None
    """The failure, including a failure to submit the run. Present when ``state`` is ``FAILED``."""

    materialized_feature_ids: Optional[List[str]] = None
    """IDs of the materialized features assigned to this run when the operation was created."""

    state: Optional[MaterializationRunProgressState] = None
    """Current state of the requested run."""

    def as_dict(self) -> dict:
        """Serializes the MaterializationRunProgress into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.error:
            body["error"] = self.error.as_dict()
        if self.materialized_feature_ids:
            body["materialized_feature_ids"] = [v for v in self.materialized_feature_ids]
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializationRunProgress into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.error:
            body["error"] = self.error
        if self.materialized_feature_ids:
            body["materialized_feature_ids"] = self.materialized_feature_ids
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializationRunProgress:
        """Deserializes the MaterializationRunProgress from a dictionary."""
        return cls(
            error=_from_dict(d, "error", DatabricksServiceExceptionWithDetailsProto),
            materialized_feature_ids=d.get("materialized_feature_ids", None),
            state=_enum(d, "state", MaterializationRunProgressState),
        )


class MaterializationRunProgressState(Enum):
    """Lifecycle state of a requested materialization run."""

    CANCELLED = "CANCELLED"
    FAILED = "FAILED"
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SUCCEEDED = "SUCCEEDED"


@dataclass
class MaterializationSet:
    """A group of materialized features created and managed as a single unit."""

    active_operation: Optional[str] = None
    """Name of the set's active operation, if any. Format: operations/{operation_id}."""

    materialization_set_id: Optional[str] = None
    """Server-assigned unique identifier for the materialization set."""

    materialized_features: Optional[List[MaterializedFeature]] = None
    """The materialized features in this set. Order is not significant. An ``UpdateMaterializationSet``
    request with ``materialized_features`` or ``*`` in its update mask deletes omitted materialized
    features."""

    readiness: Optional[MaterializationReadiness] = None
    """The set's readiness, from its members' readiness and its active operation."""

    def as_dict(self) -> dict:
        """Serializes the MaterializationSet into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.active_operation is not None:
            body["active_operation"] = self.active_operation
        if self.materialization_set_id is not None:
            body["materialization_set_id"] = self.materialization_set_id
        if self.materialized_features:
            body["materialized_features"] = [v.as_dict() for v in self.materialized_features]
        if self.readiness:
            body["readiness"] = self.readiness.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializationSet into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.active_operation is not None:
            body["active_operation"] = self.active_operation
        if self.materialization_set_id is not None:
            body["materialization_set_id"] = self.materialization_set_id
        if self.materialized_features:
            body["materialized_features"] = self.materialized_features
        if self.readiness:
            body["readiness"] = self.readiness
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializationSet:
        """Deserializes the MaterializationSet from a dictionary."""
        return cls(
            active_operation=d.get("active_operation", None),
            materialization_set_id=d.get("materialization_set_id", None),
            materialized_features=_repeated_dict(d, "materialized_features", MaterializedFeature),
            readiness=_from_dict(d, "readiness", MaterializationReadiness),
        )


@dataclass
class MaterializationSetDeletionProgress:
    """What a partly failed DeleteMaterializationSet got through, attached to the error so a caller can
    tell which materialized feature members are gone and which ones still need attention. The set
    itself is left in place whenever any member failed, so a retry can still find the members."""

    deleted_materialized_feature_ids: Optional[List[str]] = None
    """Members that are no longer materialized, including any that were already gone."""

    failed_materialized_features: Optional[List[MaterializedFeatureChangeFailure]] = None
    """Members that could not be deleted, one entry each."""

    def as_dict(self) -> dict:
        """Serializes the MaterializationSetDeletionProgress into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.deleted_materialized_feature_ids:
            body["deleted_materialized_feature_ids"] = [v for v in self.deleted_materialized_feature_ids]
        if self.failed_materialized_features:
            body["failed_materialized_features"] = [v.as_dict() for v in self.failed_materialized_features]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializationSetDeletionProgress into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.deleted_materialized_feature_ids:
            body["deleted_materialized_feature_ids"] = self.deleted_materialized_feature_ids
        if self.failed_materialized_features:
            body["failed_materialized_features"] = self.failed_materialized_features
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializationSetDeletionProgress:
        """Deserializes the MaterializationSetDeletionProgress from a dictionary."""
        return cls(
            deleted_materialized_feature_ids=d.get("deleted_materialized_feature_ids", None),
            failed_materialized_features=_repeated_dict(
                d, "failed_materialized_features", MaterializedFeatureChangeFailure
            ),
        )


@dataclass
class MaterializationSetOperationMetadata:
    """Progress of a materialization set operation."""

    create_time: Optional[Timestamp] = None
    """Time at which the operation was requested."""

    deletion_progress: Optional[MaterializationSetDeletionProgress] = None
    """Set by a ``DeleteMaterializationSet`` operation."""

    feature_full_names: Optional[List[str]] = None
    """Full names of the features the set materializes, one entry per feature."""

    materialization_set_id: Optional[str] = None
    """ID of the materialization set the operation targets."""

    state: Optional[MaterializationSetOperationMetadataState] = None
    """Current state of the operation."""

    trigger_progress: Optional[MaterializationSetTriggerProgress] = None
    """Set by a ``TriggerMaterializationSet`` operation."""

    update_progress: Optional[MaterializationSetUpdateProgress] = None
    """Set by an ``UpdateMaterializationSet`` operation."""

    def as_dict(self) -> dict:
        """Serializes the MaterializationSetOperationMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.deletion_progress:
            body["deletion_progress"] = self.deletion_progress.as_dict()
        if self.feature_full_names:
            body["feature_full_names"] = [v for v in self.feature_full_names]
        if self.materialization_set_id is not None:
            body["materialization_set_id"] = self.materialization_set_id
        if self.state is not None:
            body["state"] = self.state.value
        if self.trigger_progress:
            body["trigger_progress"] = self.trigger_progress.as_dict()
        if self.update_progress:
            body["update_progress"] = self.update_progress.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializationSetOperationMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.deletion_progress:
            body["deletion_progress"] = self.deletion_progress
        if self.feature_full_names:
            body["feature_full_names"] = self.feature_full_names
        if self.materialization_set_id is not None:
            body["materialization_set_id"] = self.materialization_set_id
        if self.state is not None:
            body["state"] = self.state
        if self.trigger_progress:
            body["trigger_progress"] = self.trigger_progress
        if self.update_progress:
            body["update_progress"] = self.update_progress
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializationSetOperationMetadata:
        """Deserializes the MaterializationSetOperationMetadata from a dictionary."""
        return cls(
            create_time=_timestamp(d, "create_time"),
            deletion_progress=_from_dict(d, "deletion_progress", MaterializationSetDeletionProgress),
            feature_full_names=d.get("feature_full_names", None),
            materialization_set_id=d.get("materialization_set_id", None),
            state=_enum(d, "state", MaterializationSetOperationMetadataState),
            trigger_progress=_from_dict(d, "trigger_progress", MaterializationSetTriggerProgress),
            update_progress=_from_dict(d, "update_progress", MaterializationSetUpdateProgress),
        )


class MaterializationSetOperationMetadataState(Enum):
    """Lifecycle state of a materialization set operation."""

    CANCELLED = "CANCELLED"
    FAILED = "FAILED"
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SUCCEEDED = "SUCCEEDED"


@dataclass
class MaterializationSetTriggerProgress:
    """Progress and outcomes of the runs requested by ``TriggerMaterializationSet``. Run outcomes are
    read from Jobs, including after the operation finishes. If Jobs no longer provides a run's
    status, reading the operation returns a status-read error.

    Once all requested runs have finished, the operation fails if any run failed. Otherwise, it is
    cancelled if any run was cancelled, and succeeds if all runs succeeded."""

    materialization_time: Optional[Timestamp] = None
    """The requested materialization time at millisecond precision. Unset if no time was specified in
    the request."""

    runs: Optional[List[MaterializationRunProgress]] = None
    """One entry per requested run, including runs that fail or are cancelled before submission."""

    def as_dict(self) -> dict:
        """Serializes the MaterializationSetTriggerProgress into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.materialization_time is not None:
            body["materialization_time"] = self.materialization_time.ToJsonString()
        if self.runs:
            body["runs"] = [v.as_dict() for v in self.runs]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializationSetTriggerProgress into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.materialization_time is not None:
            body["materialization_time"] = self.materialization_time
        if self.runs:
            body["runs"] = self.runs
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializationSetTriggerProgress:
        """Deserializes the MaterializationSetTriggerProgress from a dictionary."""
        return cls(
            materialization_time=_timestamp(d, "materialization_time"),
            runs=_repeated_dict(d, "runs", MaterializationRunProgress),
        )


@dataclass
class MaterializationSetUpdateProgress:
    """Progress and outcomes of an ``UpdateMaterializationSet`` operation."""

    deleted_materialized_feature_ids: Optional[List[str]] = None
    """IDs of materialized features that were deleted."""

    failed_materialized_features: Optional[List[MaterializedFeatureChangeFailure]] = None
    """Materialized features that could not be updated or deleted, one entry each."""

    updated_materialized_feature_ids: Optional[List[str]] = None
    """IDs of materialized features whose mutable state was updated."""

    def as_dict(self) -> dict:
        """Serializes the MaterializationSetUpdateProgress into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.deleted_materialized_feature_ids:
            body["deleted_materialized_feature_ids"] = [v for v in self.deleted_materialized_feature_ids]
        if self.failed_materialized_features:
            body["failed_materialized_features"] = [v.as_dict() for v in self.failed_materialized_features]
        if self.updated_materialized_feature_ids:
            body["updated_materialized_feature_ids"] = [v for v in self.updated_materialized_feature_ids]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializationSetUpdateProgress into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.deleted_materialized_feature_ids:
            body["deleted_materialized_feature_ids"] = self.deleted_materialized_feature_ids
        if self.failed_materialized_features:
            body["failed_materialized_features"] = self.failed_materialized_features
        if self.updated_materialized_feature_ids:
            body["updated_materialized_feature_ids"] = self.updated_materialized_feature_ids
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializationSetUpdateProgress:
        """Deserializes the MaterializationSetUpdateProgress from a dictionary."""
        return cls(
            deleted_materialized_feature_ids=d.get("deleted_materialized_feature_ids", None),
            failed_materialized_features=_repeated_dict(
                d, "failed_materialized_features", MaterializedFeatureChangeFailure
            ),
            updated_materialized_feature_ids=d.get("updated_materialized_feature_ids", None),
        )


@dataclass
class MaterializationSuccessNotification:
    """Recipients to notify when a materialization run succeeds."""

    destination_ids: Optional[List[str]] = None
    """IDs of the notification destinations (for example Slack, Microsoft Teams, PagerDuty, or a
    generic webhook) to notify. Not supported for streaming materialized features."""

    email_addresses: Optional[List[str]] = None
    """Email addresses to notify."""

    def as_dict(self) -> dict:
        """Serializes the MaterializationSuccessNotification into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.destination_ids:
            body["destination_ids"] = [v for v in self.destination_ids]
        if self.email_addresses:
            body["email_addresses"] = [v for v in self.email_addresses]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializationSuccessNotification into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.destination_ids:
            body["destination_ids"] = self.destination_ids
        if self.email_addresses:
            body["email_addresses"] = self.email_addresses
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializationSuccessNotification:
        """Deserializes the MaterializationSuccessNotification from a dictionary."""
        return cls(destination_ids=d.get("destination_ids", None), email_addresses=d.get("email_addresses", None))


class MaterializationView(Enum):
    """Controls which readiness details are returned."""

    MATERIALIZATION_VIEW_BASIC = "MATERIALIZATION_VIEW_BASIC"
    MATERIALIZATION_VIEW_FULL = "MATERIALIZATION_VIEW_FULL"


@dataclass
class MaterializedFeature:
    """A materialized feature represents a feature that is continuously computed and stored."""

    feature_name: str
    """The full name of the feature in Unity Catalog."""

    budget_policy_id: Optional[str] = None
    """The ID of the budget policy used to attribute the serverless compute cost of this
    materialization. If not specified, a default budget policy may be applied."""

    cron_schedule: Optional[str] = None

    cron_schedule_trigger: Optional[CronSchedule] = None
    """A cron-based schedule trigger for batch materialization."""

    external_trigger: Optional[ExternalTrigger] = None
    """A trigger that disables automatic materialization, including the initial run at creation. Runs
    are instead triggered through the ``TriggerMaterializationSet`` API. Supported only for batch
    materializations in a materialization set."""

    is_online: Optional[bool] = None
    """True if this is an online materialized feature. False if it is an offline materialized feature."""

    job_id: Optional[int] = None
    """The ID of the job that materializes the feature. This is present for both batch and streaming
    features."""

    last_materialization_time: Optional[str] = None
    """The timestamp when the pipeline last ran and updated the materialized feature values. If the
    pipeline has not run yet, this field will be null."""

    latest_backfill_operation: Optional[str] = None
    """Name of the latest backfill operation on this materialized feature. Format:
    operations/{operation_id}."""

    materialization_set_id: Optional[str] = None
    """The ID of the materialization set containing this materialized feature. Unset for a materialized
    feature that is not part of a set."""

    materialized_feature_id: Optional[str] = None
    """Server-assigned unique identifier for the materialized feature."""

    notifications: Optional[MaterializationNotifications] = None
    """Notification configuration around the lifecycle of the job or pipeline that materializes this
    feature. Features which are materialized in the same pipeline will share the same notification."""

    offline_store_config: Optional[OfflineStoreConfig] = None
    """Destination for writing feature values to an offline Delta table. The resulting table is
    returned as ``table_name``."""

    online_store_config: Optional[OnlineStoreConfig] = None
    """Destination for writing feature values to an online Lakebase table. The resulting table is
    returned as ``table_name``."""

    operations: Optional[MaterializedFeatureOperations] = None
    """Operations associated with this materialized feature."""

    pipeline_id: Optional[str] = None
    """The ID of the pipeline that materializes this feature. This is only present for streaming
    features."""

    pipeline_schedule_state: Optional[MaterializedFeaturePipelineScheduleState] = None
    """Deprecated: This legacy pipeline setting does not control batch job scheduling."""

    readiness: Optional[MaterializationReadiness] = None
    """Whether the materialization job or pipeline of the materialized feature has run.
    ListMaterializedFeatures leaves it unset."""

    streaming_mode: Optional[StreamingMode] = None
    """The Structured Streaming trigger mode used for materialization. Real-time mode (RTM) targets
    sub-second latency for operational workloads; micro-batch mode (MBM) favors cost efficiency for
    ETL and analytics workloads."""

    table_name: Optional[str] = None
    """The fully qualified Unity Catalog path to the table containing the materialized feature (Delta
    table or Lakebase table). Output only."""

    table_trigger: Optional[TableTrigger] = None
    """A trigger that starts batch materialization when the upstream source table changes."""

    tags: Optional[Dict[str, str]] = None
    """Custom tags to associate with this materialization. They are applied to the materialization job
    (for batch features) or pipeline (for streaming features) and forwarded to the underlying
    compute as cluster tags, so materialization cost can be attributed in the billing system tables.
    These tags apply only to the materialization compute; they are not applied to the Unity Catalog
    Feature resource itself, whose tags are managed separately through the Unity Catalog tagging
    API. A maximum of 25 tags is supported; keys and values are subject to the same limitations as
    cluster tags."""

    def as_dict(self) -> dict:
        """Serializes the MaterializedFeature into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.budget_policy_id is not None:
            body["budget_policy_id"] = self.budget_policy_id
        if self.cron_schedule is not None:
            body["cron_schedule"] = self.cron_schedule
        if self.cron_schedule_trigger:
            body["cron_schedule_trigger"] = self.cron_schedule_trigger.as_dict()
        if self.external_trigger:
            body["external_trigger"] = self.external_trigger.as_dict()
        if self.feature_name is not None:
            body["feature_name"] = self.feature_name
        if self.is_online is not None:
            body["is_online"] = self.is_online
        if self.job_id is not None:
            body["job_id"] = self.job_id
        if self.last_materialization_time is not None:
            body["last_materialization_time"] = self.last_materialization_time
        if self.latest_backfill_operation is not None:
            body["latest_backfill_operation"] = self.latest_backfill_operation
        if self.materialization_set_id is not None:
            body["materialization_set_id"] = self.materialization_set_id
        if self.materialized_feature_id is not None:
            body["materialized_feature_id"] = self.materialized_feature_id
        if self.notifications:
            body["notifications"] = self.notifications.as_dict()
        if self.offline_store_config:
            body["offline_store_config"] = self.offline_store_config.as_dict()
        if self.online_store_config:
            body["online_store_config"] = self.online_store_config.as_dict()
        if self.operations:
            body["operations"] = self.operations.as_dict()
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.pipeline_schedule_state is not None:
            body["pipeline_schedule_state"] = self.pipeline_schedule_state.value
        if self.readiness:
            body["readiness"] = self.readiness.as_dict()
        if self.streaming_mode:
            body["streaming_mode"] = self.streaming_mode.as_dict()
        if self.table_name is not None:
            body["table_name"] = self.table_name
        if self.table_trigger:
            body["table_trigger"] = self.table_trigger.as_dict()
        if self.tags:
            body["tags"] = self.tags
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializedFeature into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.budget_policy_id is not None:
            body["budget_policy_id"] = self.budget_policy_id
        if self.cron_schedule is not None:
            body["cron_schedule"] = self.cron_schedule
        if self.cron_schedule_trigger:
            body["cron_schedule_trigger"] = self.cron_schedule_trigger
        if self.external_trigger:
            body["external_trigger"] = self.external_trigger
        if self.feature_name is not None:
            body["feature_name"] = self.feature_name
        if self.is_online is not None:
            body["is_online"] = self.is_online
        if self.job_id is not None:
            body["job_id"] = self.job_id
        if self.last_materialization_time is not None:
            body["last_materialization_time"] = self.last_materialization_time
        if self.latest_backfill_operation is not None:
            body["latest_backfill_operation"] = self.latest_backfill_operation
        if self.materialization_set_id is not None:
            body["materialization_set_id"] = self.materialization_set_id
        if self.materialized_feature_id is not None:
            body["materialized_feature_id"] = self.materialized_feature_id
        if self.notifications:
            body["notifications"] = self.notifications
        if self.offline_store_config:
            body["offline_store_config"] = self.offline_store_config
        if self.online_store_config:
            body["online_store_config"] = self.online_store_config
        if self.operations:
            body["operations"] = self.operations
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.pipeline_schedule_state is not None:
            body["pipeline_schedule_state"] = self.pipeline_schedule_state
        if self.readiness:
            body["readiness"] = self.readiness
        if self.streaming_mode:
            body["streaming_mode"] = self.streaming_mode
        if self.table_name is not None:
            body["table_name"] = self.table_name
        if self.table_trigger:
            body["table_trigger"] = self.table_trigger
        if self.tags:
            body["tags"] = self.tags
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializedFeature:
        """Deserializes the MaterializedFeature from a dictionary."""
        return cls(
            budget_policy_id=d.get("budget_policy_id", None),
            cron_schedule=d.get("cron_schedule", None),
            cron_schedule_trigger=_from_dict(d, "cron_schedule_trigger", CronSchedule),
            external_trigger=_from_dict(d, "external_trigger", ExternalTrigger),
            feature_name=d.get("feature_name", None),
            is_online=d.get("is_online", None),
            job_id=_int64(d, "job_id"),
            last_materialization_time=d.get("last_materialization_time", None),
            latest_backfill_operation=d.get("latest_backfill_operation", None),
            materialization_set_id=d.get("materialization_set_id", None),
            materialized_feature_id=d.get("materialized_feature_id", None),
            notifications=_from_dict(d, "notifications", MaterializationNotifications),
            offline_store_config=_from_dict(d, "offline_store_config", OfflineStoreConfig),
            online_store_config=_from_dict(d, "online_store_config", OnlineStoreConfig),
            operations=_from_dict(d, "operations", MaterializedFeatureOperations),
            pipeline_id=d.get("pipeline_id", None),
            pipeline_schedule_state=_enum(d, "pipeline_schedule_state", MaterializedFeaturePipelineScheduleState),
            readiness=_from_dict(d, "readiness", MaterializationReadiness),
            streaming_mode=_from_dict(d, "streaming_mode", StreamingMode),
            table_name=d.get("table_name", None),
            table_trigger=_from_dict(d, "table_trigger", TableTrigger),
            tags=d.get("tags", None),
        )


@dataclass
class MaterializedFeatureChangeFailure:
    """Why one materialization set member could not be changed."""

    error_code: Optional[str] = None
    """Databricks error code name of the failure, for example "RESOURCE_CONFLICT"."""

    materialized_feature_id: Optional[str] = None
    """The member that could not be changed."""

    message: Optional[str] = None
    """The failure's message."""

    def as_dict(self) -> dict:
        """Serializes the MaterializedFeatureChangeFailure into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.error_code is not None:
            body["error_code"] = self.error_code
        if self.materialized_feature_id is not None:
            body["materialized_feature_id"] = self.materialized_feature_id
        if self.message is not None:
            body["message"] = self.message
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializedFeatureChangeFailure into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.error_code is not None:
            body["error_code"] = self.error_code
        if self.materialized_feature_id is not None:
            body["materialized_feature_id"] = self.materialized_feature_id
        if self.message is not None:
            body["message"] = self.message
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializedFeatureChangeFailure:
        """Deserializes the MaterializedFeatureChangeFailure from a dictionary."""
        return cls(
            error_code=d.get("error_code", None),
            materialized_feature_id=d.get("materialized_feature_id", None),
            message=d.get("message", None),
        )


@dataclass
class MaterializedFeatureOperations:
    """References to operations on a materialized feature."""

    latest_entity_purge_operation: Optional[str] = None
    """Name of the latest entity purge operation. Format: operations/{operation_id}."""

    def as_dict(self) -> dict:
        """Serializes the MaterializedFeatureOperations into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.latest_entity_purge_operation is not None:
            body["latest_entity_purge_operation"] = self.latest_entity_purge_operation
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaterializedFeatureOperations into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.latest_entity_purge_operation is not None:
            body["latest_entity_purge_operation"] = self.latest_entity_purge_operation
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaterializedFeatureOperations:
        """Deserializes the MaterializedFeatureOperations from a dictionary."""
        return cls(latest_entity_purge_operation=d.get("latest_entity_purge_operation", None))


class MaterializedFeaturePipelineScheduleState(Enum):
    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"
    SNAPSHOT = "SNAPSHOT"


@dataclass
class MaxFunction:
    """Computes the maximum value."""

    input: str
    """The input column from which the maximum is computed."""

    def as_dict(self) -> dict:
        """Serializes the MaxFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MaxFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MaxFunction:
        """Deserializes the MaxFunction from a dictionary."""
        return cls(input=d.get("input", None))


@dataclass
class Metric:
    """Metric associated with a run, represented as a key-value pair."""

    dataset_digest: Optional[str] = None
    """The dataset digest of the dataset associated with the metric, e.g. an md5 hash of the dataset
    that uniquely identifies it within datasets of the same name."""

    dataset_name: Optional[str] = None
    """The name of the dataset associated with the metric. E.g. “my.uc.table@2”
    “nyc-taxi-dataset”, “fantastic-elk-3”"""

    key: Optional[str] = None
    """The key identifying the metric."""

    model_id: Optional[str] = None
    """The ID of the logged model or registered model version associated with the metric, if
    applicable."""

    run_id: Optional[str] = None
    """The ID of the run containing the metric."""

    step: Optional[int] = None
    """The step at which the metric was logged."""

    timestamp: Optional[int] = None
    """Time at which the metric was recorded, as a Unix timestamp in milliseconds."""

    value: Optional[float] = None
    """The value of the metric."""

    def as_dict(self) -> dict:
        """Serializes the Metric into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dataset_digest is not None:
            body["dataset_digest"] = self.dataset_digest
        if self.dataset_name is not None:
            body["dataset_name"] = self.dataset_name
        if self.key is not None:
            body["key"] = self.key
        if self.model_id is not None:
            body["model_id"] = self.model_id
        if self.run_id is not None:
            body["run_id"] = self.run_id
        if self.step is not None:
            body["step"] = self.step
        if self.timestamp is not None:
            body["timestamp"] = self.timestamp
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Metric into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dataset_digest is not None:
            body["dataset_digest"] = self.dataset_digest
        if self.dataset_name is not None:
            body["dataset_name"] = self.dataset_name
        if self.key is not None:
            body["key"] = self.key
        if self.model_id is not None:
            body["model_id"] = self.model_id
        if self.run_id is not None:
            body["run_id"] = self.run_id
        if self.step is not None:
            body["step"] = self.step
        if self.timestamp is not None:
            body["timestamp"] = self.timestamp
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Metric:
        """Deserializes the Metric from a dictionary."""
        return cls(
            dataset_digest=d.get("dataset_digest", None),
            dataset_name=d.get("dataset_name", None),
            key=d.get("key", None),
            model_id=d.get("model_id", None),
            run_id=d.get("run_id", None),
            step=_int64(d, "step"),
            timestamp=_int64(d, "timestamp"),
            value=d.get("value", None),
        )


@dataclass
class MinFunction:
    """Computes the minimum value."""

    input: str
    """The input column from which the minimum is computed."""

    def as_dict(self) -> dict:
        """Serializes the MinFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MinFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MinFunction:
        """Deserializes the MinFunction from a dictionary."""
        return cls(input=d.get("input", None))


@dataclass
class Model:
    creation_timestamp: Optional[int] = None
    """Timestamp recorded when this ``registered_model`` was created."""

    description: Optional[str] = None
    """Description of this ``registered_model``."""

    last_updated_timestamp: Optional[int] = None
    """Timestamp recorded when metadata for this ``registered_model`` was last updated."""

    latest_versions: Optional[List[ModelVersion]] = None
    """Collection of latest model versions for each stage. Only contains models with current ``READY``
    status."""

    name: Optional[str] = None
    """Unique name for the model."""

    tags: Optional[List[ModelTag]] = None
    """Tags: Additional metadata key-value pairs for this ``registered_model``."""

    user_id: Optional[str] = None
    """User that created this ``registered_model``"""

    def as_dict(self) -> dict:
        """Serializes the Model into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.description is not None:
            body["description"] = self.description
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.latest_versions:
            body["latest_versions"] = [v.as_dict() for v in self.latest_versions]
        if self.name is not None:
            body["name"] = self.name
        if self.tags:
            body["tags"] = [v.as_dict() for v in self.tags]
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Model into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.description is not None:
            body["description"] = self.description
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.latest_versions:
            body["latest_versions"] = self.latest_versions
        if self.name is not None:
            body["name"] = self.name
        if self.tags:
            body["tags"] = self.tags
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Model:
        """Deserializes the Model from a dictionary."""
        return cls(
            creation_timestamp=_int64(d, "creation_timestamp"),
            description=d.get("description", None),
            last_updated_timestamp=_int64(d, "last_updated_timestamp"),
            latest_versions=_repeated_dict(d, "latest_versions", ModelVersion),
            name=d.get("name", None),
            tags=_repeated_dict(d, "tags", ModelTag),
            user_id=d.get("user_id", None),
        )


@dataclass
class ModelDatabricks:
    creation_timestamp: Optional[int] = None
    """Creation time of the object, as a Unix timestamp in milliseconds."""

    description: Optional[str] = None
    """User-specified description for the object."""

    id: Optional[str] = None
    """Unique identifier for the object."""

    last_updated_timestamp: Optional[int] = None
    """Last update time of the object, as a Unix timestamp in milliseconds."""

    latest_versions: Optional[List[ModelVersion]] = None
    """Array of model versions, each the latest version for its stage."""

    name: Optional[str] = None
    """Name of the model."""

    permission_level: Optional[PermissionLevel] = None
    """Permission level granted for the requesting user on this registered model"""

    tags: Optional[List[ModelTag]] = None
    """Array of tags associated with the model."""

    user_id: Optional[str] = None
    """The username of the user that created the object."""

    def as_dict(self) -> dict:
        """Serializes the ModelDatabricks into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.description is not None:
            body["description"] = self.description
        if self.id is not None:
            body["id"] = self.id
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.latest_versions:
            body["latest_versions"] = [v.as_dict() for v in self.latest_versions]
        if self.name is not None:
            body["name"] = self.name
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level.value
        if self.tags:
            body["tags"] = [v.as_dict() for v in self.tags]
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelDatabricks into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.description is not None:
            body["description"] = self.description
        if self.id is not None:
            body["id"] = self.id
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.latest_versions:
            body["latest_versions"] = self.latest_versions
        if self.name is not None:
            body["name"] = self.name
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level
        if self.tags:
            body["tags"] = self.tags
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelDatabricks:
        """Deserializes the ModelDatabricks from a dictionary."""
        return cls(
            creation_timestamp=_int64(d, "creation_timestamp"),
            description=d.get("description", None),
            id=d.get("id", None),
            last_updated_timestamp=_int64(d, "last_updated_timestamp"),
            latest_versions=_repeated_dict(d, "latest_versions", ModelVersion),
            name=d.get("name", None),
            permission_level=_enum(d, "permission_level", PermissionLevel),
            tags=_repeated_dict(d, "tags", ModelTag),
            user_id=d.get("user_id", None),
        )


@dataclass
class ModelInput:
    """Represents a LoggedModel or Registered Model Version input to a Run."""

    model_id: str
    """The unique identifier of the model."""

    def as_dict(self) -> dict:
        """Serializes the ModelInput into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model_id is not None:
            body["model_id"] = self.model_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelInput into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model_id is not None:
            body["model_id"] = self.model_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelInput:
        """Deserializes the ModelInput from a dictionary."""
        return cls(model_id=d.get("model_id", None))


@dataclass
class ModelOutput:
    """Represents a LoggedModel output of a Run."""

    model_id: str
    """The unique identifier of the model."""

    step: int
    """The step at which the model was produced."""

    def as_dict(self) -> dict:
        """Serializes the ModelOutput into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model_id is not None:
            body["model_id"] = self.model_id
        if self.step is not None:
            body["step"] = self.step
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelOutput into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model_id is not None:
            body["model_id"] = self.model_id
        if self.step is not None:
            body["step"] = self.step
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelOutput:
        """Deserializes the ModelOutput from a dictionary."""
        return cls(model_id=d.get("model_id", None), step=_int64(d, "step"))


@dataclass
class ModelTag:
    """Tag for a registered model"""

    key: Optional[str] = None
    """The tag key."""

    value: Optional[str] = None
    """The tag value."""

    def as_dict(self) -> dict:
        """Serializes the ModelTag into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelTag into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelTag:
        """Deserializes the ModelTag from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


@dataclass
class ModelVersion:
    """A version of a registered model in the Workspace Model Registry. Each version points to the
    model artifacts it was registered from and moves through the stages ``None``, ``Staging``,
    ``Production`` and ``Archived``."""

    creation_timestamp: Optional[int] = None
    """Time when the model version was created, as a Unix timestamp in milliseconds."""

    current_stage: Optional[str] = None
    """Current stage of the model version. Valid values are ``None``, ``Staging``, ``Production`` and
    ``Archived``. A new model version starts in ``None``."""

    description: Optional[str] = None
    """User-provided description of the model version."""

    last_updated_timestamp: Optional[int] = None
    """Time when the metadata of the model version was last updated, as a Unix timestamp in
    milliseconds."""

    name: Optional[str] = None
    """Name of the registered model that the version belongs to."""

    run_id: Optional[str] = None
    """ID of the MLflow run that produced the model artifacts, if ``source`` comes from a run in the
    MLflow tracking server."""

    run_link: Optional[str] = None
    """URL of the MLflow run that generated the model version, as given in the create request. It is
    typically set when the run is hosted on a different tracking server than the registry."""

    source: Optional[str] = None
    """URI of the model artifacts that the model version was registered from, as given in the create
    request."""

    status: Optional[ModelVersionStatus] = None
    """Registration status of the model version. The version can be used once the status is ``READY``."""

    status_message: Optional[str] = None
    """Details on the current ``status``, such as the reason why registration failed."""

    tags: Optional[List[ModelVersionTag]] = None
    """Key-value tags attached to the model version."""

    user_id: Optional[str] = None
    """User that created this ``model_version``."""

    version: Optional[str] = None
    """Version number of the model version, as a string. Version numbers start at 1 for each registered
    model."""

    def as_dict(self) -> dict:
        """Serializes the ModelVersion into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.current_stage is not None:
            body["current_stage"] = self.current_stage
        if self.description is not None:
            body["description"] = self.description
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.name is not None:
            body["name"] = self.name
        if self.run_id is not None:
            body["run_id"] = self.run_id
        if self.run_link is not None:
            body["run_link"] = self.run_link
        if self.source is not None:
            body["source"] = self.source
        if self.status is not None:
            body["status"] = self.status.value
        if self.status_message is not None:
            body["status_message"] = self.status_message
        if self.tags:
            body["tags"] = [v.as_dict() for v in self.tags]
        if self.user_id is not None:
            body["user_id"] = self.user_id
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelVersion into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.current_stage is not None:
            body["current_stage"] = self.current_stage
        if self.description is not None:
            body["description"] = self.description
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.name is not None:
            body["name"] = self.name
        if self.run_id is not None:
            body["run_id"] = self.run_id
        if self.run_link is not None:
            body["run_link"] = self.run_link
        if self.source is not None:
            body["source"] = self.source
        if self.status is not None:
            body["status"] = self.status
        if self.status_message is not None:
            body["status_message"] = self.status_message
        if self.tags:
            body["tags"] = self.tags
        if self.user_id is not None:
            body["user_id"] = self.user_id
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelVersion:
        """Deserializes the ModelVersion from a dictionary."""
        return cls(
            creation_timestamp=_int64(d, "creation_timestamp"),
            current_stage=d.get("current_stage", None),
            description=d.get("description", None),
            last_updated_timestamp=_int64(d, "last_updated_timestamp"),
            name=d.get("name", None),
            run_id=d.get("run_id", None),
            run_link=d.get("run_link", None),
            source=d.get("source", None),
            status=_enum(d, "status", ModelVersionStatus),
            status_message=d.get("status_message", None),
            tags=_repeated_dict(d, "tags", ModelVersionTag),
            user_id=d.get("user_id", None),
            version=d.get("version", None),
        )


@dataclass
class ModelVersionDatabricks:
    creation_timestamp: Optional[int] = None
    """Creation time of the object, as a Unix timestamp in milliseconds."""

    current_stage: Optional[str] = None
    """Current stage of the model version. Valid values are ``None``, ``Staging``, ``Production`` and
    ``Archived``."""

    description: Optional[str] = None
    """User-specified description for the object."""

    email_subscription_status: Optional[RegistryEmailSubscriptionType] = None
    """Email Subscription Status: This is the subscription status of the user to the model version
    Users get subscribed by interacting with the model version."""

    feature_list: Optional[FeatureList] = None
    """Feature lineage of ``model_version``."""

    last_updated_timestamp: Optional[int] = None
    """Time of the object at last update, as a Unix timestamp in milliseconds."""

    name: Optional[str] = None
    """Name of the model."""

    open_requests: Optional[List[Activity]] = None
    """Open stage transition requests for the model version."""

    permission_level: Optional[PermissionLevel] = None
    """Permission level of the requesting user on the registered model that the version belongs to."""

    run_id: Optional[str] = None
    """Unique identifier for the MLflow tracking run associated with the source model artifacts."""

    run_link: Optional[str] = None
    """URL of the run associated with the model artifacts. This field is set at model version creation
    time only for model versions whose source run is from a tracking server that is different from
    the registry server."""

    source: Optional[str] = None
    """URI that indicates the location of the source model artifacts. This is used when creating the
    model version."""

    status: Optional[Status] = None
    """Registration status of the model version. The version can be used once the status is ``READY``."""

    status_message: Optional[str] = None
    """Details on the current status, for example why registration failed."""

    tags: Optional[List[ModelVersionTag]] = None
    """Array of tags that are associated with the model version."""

    user_id: Optional[str] = None
    """The username of the user that created the object."""

    version: Optional[str] = None
    """Version of the model."""

    def as_dict(self) -> dict:
        """Serializes the ModelVersionDatabricks into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.current_stage is not None:
            body["current_stage"] = self.current_stage
        if self.description is not None:
            body["description"] = self.description
        if self.email_subscription_status is not None:
            body["email_subscription_status"] = self.email_subscription_status.value
        if self.feature_list:
            body["feature_list"] = self.feature_list.as_dict()
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.name is not None:
            body["name"] = self.name
        if self.open_requests:
            body["open_requests"] = [v.as_dict() for v in self.open_requests]
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level.value
        if self.run_id is not None:
            body["run_id"] = self.run_id
        if self.run_link is not None:
            body["run_link"] = self.run_link
        if self.source is not None:
            body["source"] = self.source
        if self.status is not None:
            body["status"] = self.status.value
        if self.status_message is not None:
            body["status_message"] = self.status_message
        if self.tags:
            body["tags"] = [v.as_dict() for v in self.tags]
        if self.user_id is not None:
            body["user_id"] = self.user_id
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelVersionDatabricks into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.current_stage is not None:
            body["current_stage"] = self.current_stage
        if self.description is not None:
            body["description"] = self.description
        if self.email_subscription_status is not None:
            body["email_subscription_status"] = self.email_subscription_status
        if self.feature_list:
            body["feature_list"] = self.feature_list
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.name is not None:
            body["name"] = self.name
        if self.open_requests:
            body["open_requests"] = self.open_requests
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level
        if self.run_id is not None:
            body["run_id"] = self.run_id
        if self.run_link is not None:
            body["run_link"] = self.run_link
        if self.source is not None:
            body["source"] = self.source
        if self.status is not None:
            body["status"] = self.status
        if self.status_message is not None:
            body["status_message"] = self.status_message
        if self.tags:
            body["tags"] = self.tags
        if self.user_id is not None:
            body["user_id"] = self.user_id
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelVersionDatabricks:
        """Deserializes the ModelVersionDatabricks from a dictionary."""
        return cls(
            creation_timestamp=_int64(d, "creation_timestamp"),
            current_stage=d.get("current_stage", None),
            description=d.get("description", None),
            email_subscription_status=_enum(d, "email_subscription_status", RegistryEmailSubscriptionType),
            feature_list=_from_dict(d, "feature_list", FeatureList),
            last_updated_timestamp=_int64(d, "last_updated_timestamp"),
            name=d.get("name", None),
            open_requests=_repeated_dict(d, "open_requests", Activity),
            permission_level=_enum(d, "permission_level", PermissionLevel),
            run_id=d.get("run_id", None),
            run_link=d.get("run_link", None),
            source=d.get("source", None),
            status=_enum(d, "status", Status),
            status_message=d.get("status_message", None),
            tags=_repeated_dict(d, "tags", ModelVersionTag),
            user_id=d.get("user_id", None),
            version=d.get("version", None),
        )


class ModelVersionStatus(Enum):
    """The status of the model version. Valid values are:

    - ``PENDING_REGISTRATION``: Request to register a new model version is pending as server
      performs background tasks.
    - ``FAILED_REGISTRATION``: Request to register a new model version has failed.
    - ``READY``: Model version is ready for use."""

    FAILED_REGISTRATION = "FAILED_REGISTRATION"
    PENDING_REGISTRATION = "PENDING_REGISTRATION"
    READY = "READY"


@dataclass
class ModelVersionTag:
    key: Optional[str] = None
    """The tag key."""

    value: Optional[str] = None
    """The tag value."""

    def as_dict(self) -> dict:
        """Serializes the ModelVersionTag into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelVersionTag into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelVersionTag:
        """Deserializes the ModelVersionTag from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


@dataclass
class MtlsConfig:
    """Mutual-TLS (mTLS) authentication configuration. The keystore (client certificate + private key)
    and truststore (CAs trusted to verify the broker) live as JKS files on Unity Catalog volumes,
    with their passwords stored in Databricks secret scopes. This matches the SSL setup pattern
    documented at
    https://docs.databricks.com/en/connect/streaming/kafka/authentication#use-ssl-to-connect-databricks-to-kafka."""

    keystore_location: str
    """Unity Catalog volume path to the JKS keystore file containing the client certificate and private
    key. e.g. "/Volumes/<catalog>/<schema>/<volume>/client.jks". The materialization compute must
    have read permission on this volume."""

    keystore_password_ref: SecretScopeReference
    """Secret-scope reference for the JKS keystore password."""

    key_password_ref: SecretScopeReference
    """Secret-scope reference for the private key password. Often the same value as the keystore
    password (keytool's default), but provided as a separate field because Apache Kafka requires it
    as a distinct option (kafka.ssl.key.password)."""

    truststore_location: str
    """Unity Catalog volume path to the JKS truststore file containing the CA certificate(s) trusted to
    verify the Kafka broker's server certificate. e.g.
    "/Volumes/<catalog>/<schema>/<volume>/truststore.jks"."""

    truststore_password_ref: SecretScopeReference
    """Secret-scope reference for the JKS truststore password."""

    disable_hostname_verification: Optional[bool] = None
    """Set to true only when the broker certificate's SAN intentionally does not match the connection
    endpoint — for example when reaching the cluster through a PrivateLink endpoint whose DNS name
    is not in the broker certificate. Skipping the hostname check removes a defense against
    man-in-the-middle attacks; do not enable casually. mTLS client authentication is unaffected by
    this option.
    
    See the Apache Kafka SSL security guide for background on this check:
    https://kafka.apache.org/42/security/encryption-and-authentication-using-ssl/#host-name-verification"""

    def as_dict(self) -> dict:
        """Serializes the MtlsConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.disable_hostname_verification is not None:
            body["disable_hostname_verification"] = self.disable_hostname_verification
        if self.key_password_ref:
            body["key_password_ref"] = self.key_password_ref.as_dict()
        if self.keystore_location is not None:
            body["keystore_location"] = self.keystore_location
        if self.keystore_password_ref:
            body["keystore_password_ref"] = self.keystore_password_ref.as_dict()
        if self.truststore_location is not None:
            body["truststore_location"] = self.truststore_location
        if self.truststore_password_ref:
            body["truststore_password_ref"] = self.truststore_password_ref.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MtlsConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.disable_hostname_verification is not None:
            body["disable_hostname_verification"] = self.disable_hostname_verification
        if self.key_password_ref:
            body["key_password_ref"] = self.key_password_ref
        if self.keystore_location is not None:
            body["keystore_location"] = self.keystore_location
        if self.keystore_password_ref:
            body["keystore_password_ref"] = self.keystore_password_ref
        if self.truststore_location is not None:
            body["truststore_location"] = self.truststore_location
        if self.truststore_password_ref:
            body["truststore_password_ref"] = self.truststore_password_ref
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MtlsConfig:
        """Deserializes the MtlsConfig from a dictionary."""
        return cls(
            disable_hostname_verification=d.get("disable_hostname_verification", None),
            key_password_ref=_from_dict(d, "key_password_ref", SecretScopeReference),
            keystore_location=d.get("keystore_location", None),
            keystore_password_ref=_from_dict(d, "keystore_password_ref", SecretScopeReference),
            truststore_location=d.get("truststore_location", None),
            truststore_password_ref=_from_dict(d, "truststore_password_ref", SecretScopeReference),
        )


@dataclass
class OfflineStoreConfig:
    """Configuration for offline store destination."""

    catalog_name: str
    """The Unity Catalog catalog name."""

    schema_name: str
    """The Unity Catalog schema name."""

    table_name_prefix: str
    """Prefix for Unity Catalog table name. The materialized feature will be stored in a table with
    this prefix and a generated postfix."""

    def as_dict(self) -> dict:
        """Serializes the OfflineStoreConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.table_name_prefix is not None:
            body["table_name_prefix"] = self.table_name_prefix
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OfflineStoreConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.table_name_prefix is not None:
            body["table_name_prefix"] = self.table_name_prefix
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OfflineStoreConfig:
        """Deserializes the OfflineStoreConfig from a dictionary."""
        return cls(
            catalog_name=d.get("catalog_name", None),
            schema_name=d.get("schema_name", None),
            table_name_prefix=d.get("table_name_prefix", None),
        )


@dataclass
class OnlineStore:
    """An OnlineStore is a logical database instance that stores and serves features online."""

    name: str
    """The name of the online store. This is the unique identifier for the online store."""

    capacity: str
    """The capacity of the online store. Valid values are "CU_1", "CU_2", "CU_4", "CU_8"."""

    creation_time: Optional[str] = None
    """The timestamp when the online store was created."""

    creator: Optional[str] = None
    """The email of the creator of the online store."""

    read_replica_count: Optional[int] = None
    """The number of read replicas for the online store. Defaults to 0."""

    state: Optional[OnlineStoreState] = None
    """The current state of the online store."""

    usage_policy_id: Optional[str] = None
    """The usage policy applied to the online store to track billing."""

    def as_dict(self) -> dict:
        """Serializes the OnlineStore into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.capacity is not None:
            body["capacity"] = self.capacity
        if self.creation_time is not None:
            body["creation_time"] = self.creation_time
        if self.creator is not None:
            body["creator"] = self.creator
        if self.name is not None:
            body["name"] = self.name
        if self.read_replica_count is not None:
            body["read_replica_count"] = self.read_replica_count
        if self.state is not None:
            body["state"] = self.state.value
        if self.usage_policy_id is not None:
            body["usage_policy_id"] = self.usage_policy_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OnlineStore into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.capacity is not None:
            body["capacity"] = self.capacity
        if self.creation_time is not None:
            body["creation_time"] = self.creation_time
        if self.creator is not None:
            body["creator"] = self.creator
        if self.name is not None:
            body["name"] = self.name
        if self.read_replica_count is not None:
            body["read_replica_count"] = self.read_replica_count
        if self.state is not None:
            body["state"] = self.state
        if self.usage_policy_id is not None:
            body["usage_policy_id"] = self.usage_policy_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OnlineStore:
        """Deserializes the OnlineStore from a dictionary."""
        return cls(
            capacity=d.get("capacity", None),
            creation_time=d.get("creation_time", None),
            creator=d.get("creator", None),
            name=d.get("name", None),
            read_replica_count=d.get("read_replica_count", None),
            state=_enum(d, "state", OnlineStoreState),
            usage_policy_id=d.get("usage_policy_id", None),
        )


@dataclass
class OnlineStoreConfig:
    """Configuration for online store destination."""

    catalog_name: str
    """The Unity Catalog catalog name. This name is also used as the Lakebase logical database name.
    Quoting is handled by the backend where needed, do not pre-quote it."""

    schema_name: str
    """The Unity Catalog schema name. This name is also used as the Lakebase schema name under the
    database. Quoting is handled by the backend where needed, do not pre-quote it."""

    table_name_prefix: str
    """Prefix for Unity Catalog table name. The materialized feature will be stored in a Lakebase table
    with this prefix and a generated postfix."""

    online_store_name: str
    """The name of the target online store."""

    serving_optimizations: Optional[OnlineStoreConfigServingOptimizations] = None
    """Read optimizations for the online table."""

    def as_dict(self) -> dict:
        """Serializes the OnlineStoreConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.online_store_name is not None:
            body["online_store_name"] = self.online_store_name
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.serving_optimizations:
            body["serving_optimizations"] = self.serving_optimizations.as_dict()
        if self.table_name_prefix is not None:
            body["table_name_prefix"] = self.table_name_prefix
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OnlineStoreConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.online_store_name is not None:
            body["online_store_name"] = self.online_store_name
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.serving_optimizations:
            body["serving_optimizations"] = self.serving_optimizations
        if self.table_name_prefix is not None:
            body["table_name_prefix"] = self.table_name_prefix
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OnlineStoreConfig:
        """Deserializes the OnlineStoreConfig from a dictionary."""
        return cls(
            catalog_name=d.get("catalog_name", None),
            online_store_name=d.get("online_store_name", None),
            schema_name=d.get("schema_name", None),
            serving_optimizations=_from_dict(d, "serving_optimizations", OnlineStoreConfigServingOptimizations),
            table_name_prefix=d.get("table_name_prefix", None),
        )


@dataclass
class OnlineStoreConfigServingOptimizations:
    """How the online table is tuned for the reads it will serve. Only supported for streaming
    materializations."""

    secondary_key_index: Optional[bool] = None
    """Adds a covering index so SecondaryKeys Features can read all of an entity's rows from the index
    alone. The index holds every Feature value, so Postgres's index limits apply: at most 32 key and
    value columns in total, and Features with ARRAY, MAP, STRUCT, APPROX_COUNT_DISTINCT or
    APPROX_PERCENTILE values cannot be materialized to a table with this optimization."""

    def as_dict(self) -> dict:
        """Serializes the OnlineStoreConfigServingOptimizations into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.secondary_key_index is not None:
            body["secondary_key_index"] = self.secondary_key_index
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OnlineStoreConfigServingOptimizations into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.secondary_key_index is not None:
            body["secondary_key_index"] = self.secondary_key_index
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OnlineStoreConfigServingOptimizations:
        """Deserializes the OnlineStoreConfigServingOptimizations from a dictionary."""
        return cls(secondary_key_index=d.get("secondary_key_index", None))


class OnlineStoreState(Enum):
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    FAILING_OVER = "FAILING_OVER"
    STARTING = "STARTING"
    STOPPED = "STOPPED"
    UPDATING = "UPDATING"


@dataclass
class Operation:
    """This resource represents a long-running operation that is the result of a network API call."""

    done: Optional[bool] = None
    """If the value is ``false``, it means the operation is still in progress. If ``true``, the
    operation is completed, and either ``error`` or ``response`` is available."""

    error: Optional[DatabricksServiceExceptionWithDetailsProto] = None
    """The error result of the operation in case of failure or cancellation."""

    metadata: Optional[dict] = None
    """Service-specific metadata associated with the operation. It typically contains progress
    information and common metadata such as create time. Some services might not provide such
    metadata."""

    name: Optional[str] = None
    """The server-assigned name, which is only unique within the same service that originally returns
    it. If you use the default HTTP mapping, the ``name`` should be a resource name ending with
    ``operations/{unique_id}``."""

    response: Optional[dict] = None
    """The normal, successful response of the operation."""

    def as_dict(self) -> dict:
        """Serializes the Operation into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.done is not None:
            body["done"] = self.done
        if self.error:
            body["error"] = self.error.as_dict()
        if self.metadata:
            body["metadata"] = self.metadata
        if self.name is not None:
            body["name"] = self.name
        if self.response:
            body["response"] = self.response
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Operation into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.done is not None:
            body["done"] = self.done
        if self.error:
            body["error"] = self.error
        if self.metadata:
            body["metadata"] = self.metadata
        if self.name is not None:
            body["name"] = self.name
        if self.response:
            body["response"] = self.response
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Operation:
        """Deserializes the Operation from a dictionary."""
        return cls(
            done=d.get("done", None),
            error=_from_dict(d, "error", DatabricksServiceExceptionWithDetailsProto),
            metadata=d.get("metadata", None),
            name=d.get("name", None),
            response=d.get("response", None),
        )


@dataclass
class Param:
    """Param associated with a run."""

    key: Optional[str] = None
    """Key identifying this param."""

    value: Optional[str] = None
    """Value associated with this param."""

    def as_dict(self) -> dict:
        """Serializes the Param into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Param into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Param:
        """Deserializes the Param from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


class PermissionLevel(Enum):
    """Permission level of the requesting user on the object. For what is allowed at each level, see
    `MLflow Model permissions
    <https://docs.databricks.com/aws/en/machine-learning/manage-model-lifecycle/workspace-model-registry#permissions>`__."""

    CAN_CREATE_REGISTERED_MODEL = "CAN_CREATE_REGISTERED_MODEL"
    CAN_EDIT = "CAN_EDIT"
    CAN_MANAGE = "CAN_MANAGE"
    CAN_MANAGE_PRODUCTION_VERSIONS = "CAN_MANAGE_PRODUCTION_VERSIONS"
    CAN_MANAGE_STAGING_VERSIONS = "CAN_MANAGE_STAGING_VERSIONS"
    CAN_READ = "CAN_READ"


@dataclass
class PipRequirements:
    """Pip requirements to install in a serving container."""

    requirements: List[str]
    """Pip requirement strings (PEP 508) or UC Volume whl paths (/Volumes/...)."""

    def as_dict(self) -> dict:
        """Serializes the PipRequirements into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.requirements:
            body["requirements"] = [v for v in self.requirements]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipRequirements into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.requirements:
            body["requirements"] = self.requirements
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipRequirements:
        """Deserializes the PipRequirements from a dictionary."""
        return cls(requirements=d.get("requirements", None))


@dataclass
class ProtoSchemaSpec:
    """A Protocol Buffer schema paired with the name of the message within it that describes the Kafka
    payload. A .proto file may declare multiple messages; message_name disambiguates."""

    schema_text: str
    """The raw .proto file text (proto2 and proto3 syntax supported, see
    https://protobuf.dev/programming-guides/proto3/ and
    https://protobuf.dev/programming-guides/proto2/)."""

    message_name: str
    """The fully-qualified name of the message within schema_text that describes the Kafka payload
    (e.g. "Event" or "com.example.Event" if schema_text declares a package). Identifies which
    message is used to decode each Kafka record — a .proto file may declare multiple messages but
    only one represents the payload. Must not be empty."""

    def as_dict(self) -> dict:
        """Serializes the ProtoSchemaSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.message_name is not None:
            body["message_name"] = self.message_name
        if self.schema_text is not None:
            body["schema_text"] = self.schema_text
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ProtoSchemaSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.message_name is not None:
            body["message_name"] = self.message_name
        if self.schema_text is not None:
            body["schema_text"] = self.schema_text
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ProtoSchemaSpec:
        """Deserializes the ProtoSchemaSpec from a dictionary."""
        return cls(message_name=d.get("message_name", None), schema_text=d.get("schema_text", None))


@dataclass
class PublishSpec:
    online_store: str
    """The name of the target online store."""

    online_table_name: str
    """The full three-part (catalog, schema, table) name of the online table."""

    publish_mode: PublishSpecPublishMode
    """The publish mode of the pipeline that syncs the online table with the source table."""

    budget_policy_id: Optional[str] = None
    """Budget policy id used to attribute the serverless compute cost of the synced online-table sync
    pipeline. Applied only when the sync pipeline is first created (the initial publish of a new
    online table); republishing to an existing online table does not update it."""

    full_feature_name: Optional[str] = None
    """Full Unity Catalog name of one of the features materialized in the source table, used to derive
    the synced online table's entity and timeseries columns. Required for view sources without a UC
    PrimaryKeyConstraint; ignored when the source already has one."""

    tags: Optional[Dict[str, str]] = None
    """Custom tags to apply to the synced online-table sync pipeline created for this publish. They are
    forwarded to the pipeline's compute as cluster tags so its cost can be attributed in the billing
    system tables. Applied only when the sync pipeline is first created (the initial publish of a
    new online table); republishing to an existing online table does not update them."""

    def as_dict(self) -> dict:
        """Serializes the PublishSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.budget_policy_id is not None:
            body["budget_policy_id"] = self.budget_policy_id
        if self.full_feature_name is not None:
            body["full_feature_name"] = self.full_feature_name
        if self.online_store is not None:
            body["online_store"] = self.online_store
        if self.online_table_name is not None:
            body["online_table_name"] = self.online_table_name
        if self.publish_mode is not None:
            body["publish_mode"] = self.publish_mode.value
        if self.tags:
            body["tags"] = self.tags
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PublishSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.budget_policy_id is not None:
            body["budget_policy_id"] = self.budget_policy_id
        if self.full_feature_name is not None:
            body["full_feature_name"] = self.full_feature_name
        if self.online_store is not None:
            body["online_store"] = self.online_store
        if self.online_table_name is not None:
            body["online_table_name"] = self.online_table_name
        if self.publish_mode is not None:
            body["publish_mode"] = self.publish_mode
        if self.tags:
            body["tags"] = self.tags
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PublishSpec:
        """Deserializes the PublishSpec from a dictionary."""
        return cls(
            budget_policy_id=d.get("budget_policy_id", None),
            full_feature_name=d.get("full_feature_name", None),
            online_store=d.get("online_store", None),
            online_table_name=d.get("online_table_name", None),
            publish_mode=_enum(d, "publish_mode", PublishSpecPublishMode),
            tags=d.get("tags", None),
        )


class PublishSpecPublishMode(Enum):
    CONTINUOUS = "CONTINUOUS"
    SNAPSHOT = "SNAPSHOT"
    TRIGGERED = "TRIGGERED"


@dataclass
class PublishTableResponse:
    online_table_name: Optional[str] = None
    """The full three-part (catalog, schema, table) name of the online table."""

    pipeline_id: Optional[str] = None
    """The ID of the pipeline that syncs the online table with the source table."""

    def as_dict(self) -> dict:
        """Serializes the PublishTableResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.online_table_name is not None:
            body["online_table_name"] = self.online_table_name
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PublishTableResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.online_table_name is not None:
            body["online_table_name"] = self.online_table_name
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PublishTableResponse:
        """Deserializes the PublishTableResponse from a dictionary."""
        return cls(online_table_name=d.get("online_table_name", None), pipeline_id=d.get("pipeline_id", None))


@dataclass
class PurgeFeatureEntitiesMetadata:
    """Progress and configuration for a feature entity purge."""

    create_time: Optional[Timestamp] = None
    """Time at which the purge operation was created."""

    delete_rows: Optional[bool] = None
    """Whether this purge deletes matching rows instead of setting feature values to null."""

    entities_table: Optional[str] = None
    """Fully qualified name of the Unity Catalog Delta table containing the entity keys to purge."""

    entities_table_version: Optional[str] = None
    """Version of the entities table used by the purge."""

    features: Optional[List[str]] = None
    """Fully qualified names of the features targeted by the purge."""

    job_id: Optional[int] = None
    """ID of the job that executes this purge."""

    state: Optional[PurgeFeatureEntitiesMetadataState] = None
    """Current state of the purge operation."""

    def as_dict(self) -> dict:
        """Serializes the PurgeFeatureEntitiesMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.delete_rows is not None:
            body["delete_rows"] = self.delete_rows
        if self.entities_table is not None:
            body["entities_table"] = self.entities_table
        if self.entities_table_version is not None:
            body["entities_table_version"] = self.entities_table_version
        if self.features:
            body["features"] = [v for v in self.features]
        if self.job_id is not None:
            body["job_id"] = self.job_id
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PurgeFeatureEntitiesMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.delete_rows is not None:
            body["delete_rows"] = self.delete_rows
        if self.entities_table is not None:
            body["entities_table"] = self.entities_table
        if self.entities_table_version is not None:
            body["entities_table_version"] = self.entities_table_version
        if self.features:
            body["features"] = self.features
        if self.job_id is not None:
            body["job_id"] = self.job_id
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PurgeFeatureEntitiesMetadata:
        """Deserializes the PurgeFeatureEntitiesMetadata from a dictionary."""
        return cls(
            create_time=_timestamp(d, "create_time"),
            delete_rows=d.get("delete_rows", None),
            entities_table=d.get("entities_table", None),
            entities_table_version=d.get("entities_table_version", None),
            features=d.get("features", None),
            job_id=_int64(d, "job_id"),
            state=_enum(d, "state", PurgeFeatureEntitiesMetadataState),
        )


class PurgeFeatureEntitiesMetadataState(Enum):
    """Lifecycle state of a feature entity purge."""

    CANCELLED = "CANCELLED"
    FAILED = "FAILED"
    PENDING = "PENDING"
    PENDING_CLEANUP = "PENDING_CLEANUP"
    PENDING_PURGE = "PENDING_PURGE"
    RUNNING = "RUNNING"
    RUNNING_CLEANUP = "RUNNING_CLEANUP"
    RUNNING_PURGE = "RUNNING_PURGE"
    SUCCEEDED = "SUCCEEDED"


@dataclass
class PurgeFeatureEntitiesResponse:
    """Result of a completed feature entity purge."""

    error: Optional[DatabricksServiceExceptionWithDetailsProto] = None
    """Operation-level error, if the purge failed outside an individual feature target."""

    metadata: Optional[PurgeFeatureEntitiesMetadata] = None
    """Metadata about the purge operation."""

    results: Optional[List[PurgeFeatureEntitiesResult]] = None
    """Per-feature purge results."""

    state: Optional[PurgeFeatureEntitiesMetadataState] = None
    """State of the purge operation."""

    def as_dict(self) -> dict:
        """Serializes the PurgeFeatureEntitiesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.error:
            body["error"] = self.error.as_dict()
        if self.metadata:
            body["metadata"] = self.metadata.as_dict()
        if self.results:
            body["results"] = [v.as_dict() for v in self.results]
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PurgeFeatureEntitiesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.error:
            body["error"] = self.error
        if self.metadata:
            body["metadata"] = self.metadata
        if self.results:
            body["results"] = self.results
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PurgeFeatureEntitiesResponse:
        """Deserializes the PurgeFeatureEntitiesResponse from a dictionary."""
        return cls(
            error=_from_dict(d, "error", DatabricksServiceExceptionWithDetailsProto),
            metadata=_from_dict(d, "metadata", PurgeFeatureEntitiesMetadata),
            results=_repeated_dict(d, "results", PurgeFeatureEntitiesResult),
            state=_enum(d, "state", PurgeFeatureEntitiesMetadataState),
        )


@dataclass
class PurgeFeatureEntitiesResult:
    """Result of purging one feature."""

    error: Optional[DatabricksServiceExceptionWithDetailsProto] = None
    """Error encountered while purging this feature, if any."""

    feature: Optional[str] = None
    """Fully qualified name of the feature that was purged."""

    offline_state: Optional[PurgeFeatureEntitiesResultState] = None
    """State of the offline purge for this feature."""

    online_state: Optional[PurgeFeatureEntitiesResultState] = None
    """State of the online purge for this feature."""

    def as_dict(self) -> dict:
        """Serializes the PurgeFeatureEntitiesResult into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.error:
            body["error"] = self.error.as_dict()
        if self.feature is not None:
            body["feature"] = self.feature
        if self.offline_state is not None:
            body["offline_state"] = self.offline_state.value
        if self.online_state is not None:
            body["online_state"] = self.online_state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PurgeFeatureEntitiesResult into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.error:
            body["error"] = self.error
        if self.feature is not None:
            body["feature"] = self.feature
        if self.offline_state is not None:
            body["offline_state"] = self.offline_state
        if self.online_state is not None:
            body["online_state"] = self.online_state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PurgeFeatureEntitiesResult:
        """Deserializes the PurgeFeatureEntitiesResult from a dictionary."""
        return cls(
            error=_from_dict(d, "error", DatabricksServiceExceptionWithDetailsProto),
            feature=d.get("feature", None),
            offline_state=_enum(d, "offline_state", PurgeFeatureEntitiesResultState),
            online_state=_enum(d, "online_state", PurgeFeatureEntitiesResultState),
        )


class PurgeFeatureEntitiesResultState(Enum):
    """Terminal state of a purge for one store type."""

    FAILED = "FAILED"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    SUCCEEDED = "SUCCEEDED"


@dataclass
class RegisteredModelAccessControlRequest:
    group_name: Optional[str] = None
    """name of the group"""

    permission_level: Optional[RegisteredModelPermissionLevel] = None

    service_principal_name: Optional[str] = None
    """application ID of a service principal"""

    user_name: Optional[str] = None
    """name of the user"""

    def as_dict(self) -> dict:
        """Serializes the RegisteredModelAccessControlRequest into a dictionary suitable for use as a JSON request body."""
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
        """Serializes the RegisteredModelAccessControlRequest into a shallow dictionary of its immediate attributes."""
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
    def from_dict(cls, d: Dict[str, Any]) -> RegisteredModelAccessControlRequest:
        """Deserializes the RegisteredModelAccessControlRequest from a dictionary."""
        return cls(
            group_name=d.get("group_name", None),
            permission_level=_enum(d, "permission_level", RegisteredModelPermissionLevel),
            service_principal_name=d.get("service_principal_name", None),
            user_name=d.get("user_name", None),
        )


@dataclass
class RegisteredModelAccessControlResponse:
    all_permissions: Optional[List[RegisteredModelPermission]] = None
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
        """Serializes the RegisteredModelAccessControlResponse into a dictionary suitable for use as a JSON request body."""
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
        """Serializes the RegisteredModelAccessControlResponse into a shallow dictionary of its immediate attributes."""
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
    def from_dict(cls, d: Dict[str, Any]) -> RegisteredModelAccessControlResponse:
        """Deserializes the RegisteredModelAccessControlResponse from a dictionary."""
        return cls(
            all_permissions=_repeated_dict(d, "all_permissions", RegisteredModelPermission),
            display_name=d.get("display_name", None),
            group_name=d.get("group_name", None),
            service_principal_name=d.get("service_principal_name", None),
            user_name=d.get("user_name", None),
        )


@dataclass
class RegisteredModelPermission:
    inherited: Optional[bool] = None

    inherited_from_object: Optional[List[str]] = None

    permission_level: Optional[RegisteredModelPermissionLevel] = None

    def as_dict(self) -> dict:
        """Serializes the RegisteredModelPermission into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.inherited is not None:
            body["inherited"] = self.inherited
        if self.inherited_from_object:
            body["inherited_from_object"] = [v for v in self.inherited_from_object]
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RegisteredModelPermission into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.inherited is not None:
            body["inherited"] = self.inherited
        if self.inherited_from_object:
            body["inherited_from_object"] = self.inherited_from_object
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RegisteredModelPermission:
        """Deserializes the RegisteredModelPermission from a dictionary."""
        return cls(
            inherited=d.get("inherited", None),
            inherited_from_object=d.get("inherited_from_object", None),
            permission_level=_enum(d, "permission_level", RegisteredModelPermissionLevel),
        )


class RegisteredModelPermissionLevel(Enum):
    """Permission level"""

    CAN_EDIT = "CAN_EDIT"
    CAN_MANAGE = "CAN_MANAGE"
    CAN_MANAGE_PRODUCTION_VERSIONS = "CAN_MANAGE_PRODUCTION_VERSIONS"
    CAN_MANAGE_STAGING_VERSIONS = "CAN_MANAGE_STAGING_VERSIONS"
    CAN_READ = "CAN_READ"


@dataclass
class RegisteredModelPermissions:
    access_control_list: Optional[List[RegisteredModelAccessControlResponse]] = None

    object_id: Optional[str] = None

    object_type: Optional[str] = None

    def as_dict(self) -> dict:
        """Serializes the RegisteredModelPermissions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_control_list:
            body["access_control_list"] = [v.as_dict() for v in self.access_control_list]
        if self.object_id is not None:
            body["object_id"] = self.object_id
        if self.object_type is not None:
            body["object_type"] = self.object_type
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RegisteredModelPermissions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_control_list:
            body["access_control_list"] = self.access_control_list
        if self.object_id is not None:
            body["object_id"] = self.object_id
        if self.object_type is not None:
            body["object_type"] = self.object_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RegisteredModelPermissions:
        """Deserializes the RegisteredModelPermissions from a dictionary."""
        return cls(
            access_control_list=_repeated_dict(d, "access_control_list", RegisteredModelAccessControlResponse),
            object_id=d.get("object_id", None),
            object_type=d.get("object_type", None),
        )


@dataclass
class RegisteredModelPermissionsDescription:
    description: Optional[str] = None

    permission_level: Optional[RegisteredModelPermissionLevel] = None

    def as_dict(self) -> dict:
        """Serializes the RegisteredModelPermissionsDescription into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.description is not None:
            body["description"] = self.description
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RegisteredModelPermissionsDescription into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.description is not None:
            body["description"] = self.description
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RegisteredModelPermissionsDescription:
        """Deserializes the RegisteredModelPermissionsDescription from a dictionary."""
        return cls(
            description=d.get("description", None),
            permission_level=_enum(d, "permission_level", RegisteredModelPermissionLevel),
        )


class RegistryEmailSubscriptionType(Enum):
    """.. note:: Experimental: This entity may change or be removed in a future release without
       warning. Email subscription types for registry notifications:

    - ``ALL_EVENTS``: Subscribed to all events.
    - ``DEFAULT``: Default subscription type.
    - ``SUBSCRIBED``: Subscribed to notifications.
    - ``UNSUBSCRIBED``: Not subscribed to notifications."""

    ALL_EVENTS = "ALL_EVENTS"
    DEFAULT = "DEFAULT"
    SUBSCRIBED = "SUBSCRIBED"
    UNSUBSCRIBED = "UNSUBSCRIBED"


@dataclass
class RegistryWebhook:
    creation_timestamp: Optional[int] = None
    """Creation time of the object, as a Unix timestamp in milliseconds."""

    description: Optional[str] = None
    """User-specified description for the webhook."""

    events: Optional[List[RegistryWebhookEvent]] = None
    """Events that can trigger a registry webhook:
    
    - ``MODEL_VERSION_CREATED``: A new model version was created for the associated model.
    - ``MODEL_VERSION_TRANSITIONED_STAGE``: A model version’s stage was changed.
    - ``TRANSITION_REQUEST_CREATED``: A user requested a model version’s stage be transitioned.
    - ``COMMENT_CREATED``: A user wrote a comment on a registered model.
    - ``REGISTERED_MODEL_CREATED``: A new registered model was created. This event type can only be
      specified for a registry-wide webhook, which can be created by not specifying a model name in
      the create request.
    - ``MODEL_VERSION_TAG_SET``: A user set a tag on the model version.
    - ``MODEL_VERSION_TRANSITIONED_TO_STAGING``: A model version was transitioned to staging.
    - ``MODEL_VERSION_TRANSITIONED_TO_PRODUCTION``: A model version was transitioned to production.
    - ``MODEL_VERSION_TRANSITIONED_TO_ARCHIVED``: A model version was archived.
    - ``TRANSITION_REQUEST_TO_STAGING_CREATED``: A user requested a model version be transitioned to
      staging.
    - ``TRANSITION_REQUEST_TO_PRODUCTION_CREATED``: A user requested a model version be transitioned
      to production.
    - ``TRANSITION_REQUEST_TO_ARCHIVED_CREATED``: A user requested a model version be archived."""

    http_url_spec: Optional[HttpUrlSpecWithoutSecret] = None

    id: Optional[str] = None
    """Webhook ID"""

    job_spec: Optional[JobSpecWithoutSecret] = None

    last_updated_timestamp: Optional[int] = None
    """Time of the object at last update, as a Unix timestamp in milliseconds."""

    model_name: Optional[str] = None
    """Name of the model whose events would trigger this webhook."""

    status: Optional[RegistryWebhookStatus] = None

    def as_dict(self) -> dict:
        """Serializes the RegistryWebhook into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.description is not None:
            body["description"] = self.description
        if self.events:
            body["events"] = [v.value for v in self.events]
        if self.http_url_spec:
            body["http_url_spec"] = self.http_url_spec.as_dict()
        if self.id is not None:
            body["id"] = self.id
        if self.job_spec:
            body["job_spec"] = self.job_spec.as_dict()
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.model_name is not None:
            body["model_name"] = self.model_name
        if self.status is not None:
            body["status"] = self.status.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RegistryWebhook into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.description is not None:
            body["description"] = self.description
        if self.events:
            body["events"] = self.events
        if self.http_url_spec:
            body["http_url_spec"] = self.http_url_spec
        if self.id is not None:
            body["id"] = self.id
        if self.job_spec:
            body["job_spec"] = self.job_spec
        if self.last_updated_timestamp is not None:
            body["last_updated_timestamp"] = self.last_updated_timestamp
        if self.model_name is not None:
            body["model_name"] = self.model_name
        if self.status is not None:
            body["status"] = self.status
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RegistryWebhook:
        """Deserializes the RegistryWebhook from a dictionary."""
        return cls(
            creation_timestamp=_int64(d, "creation_timestamp"),
            description=d.get("description", None),
            events=_repeated_enum(d, "events", RegistryWebhookEvent),
            http_url_spec=_from_dict(d, "http_url_spec", HttpUrlSpecWithoutSecret),
            id=d.get("id", None),
            job_spec=_from_dict(d, "job_spec", JobSpecWithoutSecret),
            last_updated_timestamp=_int64(d, "last_updated_timestamp"),
            model_name=d.get("model_name", None),
            status=_enum(d, "status", RegistryWebhookStatus),
        )


class RegistryWebhookEvent(Enum):
    COMMENT_CREATED = "COMMENT_CREATED"
    MODEL_VERSION_CREATED = "MODEL_VERSION_CREATED"
    MODEL_VERSION_TAG_SET = "MODEL_VERSION_TAG_SET"
    MODEL_VERSION_TRANSITIONED_STAGE = "MODEL_VERSION_TRANSITIONED_STAGE"
    MODEL_VERSION_TRANSITIONED_TO_ARCHIVED = "MODEL_VERSION_TRANSITIONED_TO_ARCHIVED"
    MODEL_VERSION_TRANSITIONED_TO_PRODUCTION = "MODEL_VERSION_TRANSITIONED_TO_PRODUCTION"
    MODEL_VERSION_TRANSITIONED_TO_STAGING = "MODEL_VERSION_TRANSITIONED_TO_STAGING"
    REGISTERED_MODEL_CREATED = "REGISTERED_MODEL_CREATED"
    TRANSITION_REQUEST_CREATED = "TRANSITION_REQUEST_CREATED"
    TRANSITION_REQUEST_TO_ARCHIVED_CREATED = "TRANSITION_REQUEST_TO_ARCHIVED_CREATED"
    TRANSITION_REQUEST_TO_PRODUCTION_CREATED = "TRANSITION_REQUEST_TO_PRODUCTION_CREATED"
    TRANSITION_REQUEST_TO_STAGING_CREATED = "TRANSITION_REQUEST_TO_STAGING_CREATED"


class RegistryWebhookStatus(Enum):
    """Enable or disable triggering the webhook, or put the webhook into test mode. The default is
    ``ACTIVE``:

    - ``ACTIVE``: Webhook is triggered when an associated event happens.
    - ``DISABLED``: Webhook is not triggered.
    - ``TEST_MODE``: Webhook can be triggered through the test endpoint, but is not triggered on a
      real event."""

    ACTIVE = "ACTIVE"
    DISABLED = "DISABLED"
    TEST_MODE = "TEST_MODE"


@dataclass
class RejectTransitionRequestResponse:
    activity: Optional[Activity] = None
    """New activity generated as a result of this operation."""

    def as_dict(self) -> dict:
        """Serializes the RejectTransitionRequestResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.activity:
            body["activity"] = self.activity.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RejectTransitionRequestResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.activity:
            body["activity"] = self.activity
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RejectTransitionRequestResponse:
        """Deserializes the RejectTransitionRequestResponse from a dictionary."""
        return cls(activity=_from_dict(d, "activity", Activity))


@dataclass
class RenameModelResponse:
    registered_model: Optional[Model] = None

    def as_dict(self) -> dict:
        """Serializes the RenameModelResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.registered_model:
            body["registered_model"] = self.registered_model.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RenameModelResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.registered_model:
            body["registered_model"] = self.registered_model
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RenameModelResponse:
        """Deserializes the RenameModelResponse from a dictionary."""
        return cls(registered_model=_from_dict(d, "registered_model", Model))


@dataclass
class RenameOutput:
    """An output name for a looked-up feature."""

    feature: str
    """Name of the feature in the feature table."""

    output: str
    """Output name for the feature."""

    def as_dict(self) -> dict:
        """Serializes the RenameOutput into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.feature is not None:
            body["feature"] = self.feature
        if self.output is not None:
            body["output"] = self.output
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RenameOutput into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.feature is not None:
            body["feature"] = self.feature
        if self.output is not None:
            body["output"] = self.output
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RenameOutput:
        """Deserializes the RenameOutput from a dictionary."""
        return cls(feature=d.get("feature", None), output=d.get("output", None))


@dataclass
class RequestSource:
    """A request-time data source whose value is provided at inference time: offline batch scoring or
    online serving endpoint"""

    dataframe_schema: Optional[str] = None
    """A schema containing scalar or nested fields, in Spark StructType JSON format (from
    df.schema.json()). This preserves field, array-element, and map-value nullability."""

    flat_schema: Optional[FlatSchema] = None
    """A flat schema with scalar-typed fields only."""

    def as_dict(self) -> dict:
        """Serializes the RequestSource into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dataframe_schema is not None:
            body["dataframe_schema"] = self.dataframe_schema
        if self.flat_schema:
            body["flat_schema"] = self.flat_schema.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RequestSource into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dataframe_schema is not None:
            body["dataframe_schema"] = self.dataframe_schema
        if self.flat_schema:
            body["flat_schema"] = self.flat_schema
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RequestSource:
        """Deserializes the RequestSource from a dictionary."""
        return cls(
            dataframe_schema=d.get("dataframe_schema", None), flat_schema=_from_dict(d, "flat_schema", FlatSchema)
        )


@dataclass
class RestoreExperimentResponse:
    def as_dict(self) -> dict:
        """Serializes the RestoreExperimentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RestoreExperimentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RestoreExperimentResponse:
        """Deserializes the RestoreExperimentResponse from a dictionary."""
        return cls()


@dataclass
class RestoreRunResponse:
    def as_dict(self) -> dict:
        """Serializes the RestoreRunResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RestoreRunResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RestoreRunResponse:
        """Deserializes the RestoreRunResponse from a dictionary."""
        return cls()


@dataclass
class RestoreRunsResponse:
    runs_restored: Optional[int] = None
    """The number of runs restored."""

    def as_dict(self) -> dict:
        """Serializes the RestoreRunsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.runs_restored is not None:
            body["runs_restored"] = self.runs_restored
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RestoreRunsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.runs_restored is not None:
            body["runs_restored"] = self.runs_restored
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RestoreRunsResponse:
        """Deserializes the RestoreRunsResponse from a dictionary."""
        return cls(runs_restored=d.get("runs_restored", None))


@dataclass
class RollingWindow:
    """A rolling time window with an optional non-negative delay."""

    delay: Optional[Duration] = None
    """Non-negative analytic lag that evaluates the window this far in the past. Use this for timing
    variations unrelated to source lateness, such as a 30-day count as of one week ago. If unset,
    the analytic lag is zero. It composes with source.lateness when both are set."""

    window_duration: Optional[Duration] = None
    """The duration of the rolling window. Must be positive when set; absent means lifetime (aggregate
    over the entity's entire history)."""

    def as_dict(self) -> dict:
        """Serializes the RollingWindow into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.delay is not None:
            body["delay"] = self.delay.ToJsonString()
        if self.window_duration is not None:
            body["window_duration"] = self.window_duration.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RollingWindow into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.delay is not None:
            body["delay"] = self.delay
        if self.window_duration is not None:
            body["window_duration"] = self.window_duration
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RollingWindow:
        """Deserializes the RollingWindow from a dictionary."""
        return cls(delay=_duration(d, "delay"), window_duration=_duration(d, "window_duration"))


@dataclass
class Run:
    """A single run."""

    data: Optional[RunData] = None
    """Run data."""

    info: Optional[RunInfo] = None
    """Run metadata."""

    inputs: Optional[RunInputs] = None
    """Run inputs."""

    def as_dict(self) -> dict:
        """Serializes the Run into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.data:
            body["data"] = self.data.as_dict()
        if self.info:
            body["info"] = self.info.as_dict()
        if self.inputs:
            body["inputs"] = self.inputs.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Run into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.data:
            body["data"] = self.data
        if self.info:
            body["info"] = self.info
        if self.inputs:
            body["inputs"] = self.inputs
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Run:
        """Deserializes the Run from a dictionary."""
        return cls(
            data=_from_dict(d, "data", RunData),
            info=_from_dict(d, "info", RunInfo),
            inputs=_from_dict(d, "inputs", RunInputs),
        )


@dataclass
class RunData:
    """Run data (metrics, params, and tags)."""

    metrics: Optional[List[Metric]] = None
    """Run metrics."""

    params: Optional[List[Param]] = None
    """Run parameters."""

    tags: Optional[List[RunTag]] = None
    """Additional metadata key-value pairs."""

    def as_dict(self) -> dict:
        """Serializes the RunData into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metrics:
            body["metrics"] = [v.as_dict() for v in self.metrics]
        if self.params:
            body["params"] = [v.as_dict() for v in self.params]
        if self.tags:
            body["tags"] = [v.as_dict() for v in self.tags]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RunData into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metrics:
            body["metrics"] = self.metrics
        if self.params:
            body["params"] = self.params
        if self.tags:
            body["tags"] = self.tags
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RunData:
        """Deserializes the RunData from a dictionary."""
        return cls(
            metrics=_repeated_dict(d, "metrics", Metric),
            params=_repeated_dict(d, "params", Param),
            tags=_repeated_dict(d, "tags", RunTag),
        )


@dataclass
class RunInfo:
    """Metadata of a single run."""

    artifact_uri: Optional[str] = None
    """URI of the directory where the run's artifacts are stored. MLflow sets it when the run is
    created, as the ``artifact_location`` of the run's experiment followed by
    ``/<run_id>/artifacts``."""

    end_time: Optional[int] = None
    """Unix timestamp of when the run ended in milliseconds."""

    experiment_id: Optional[str] = None
    """ID of the experiment that the run belongs to."""

    lifecycle_stage: Optional[str] = None
    """Current life cycle stage of the run: ``active`` or ``deleted``."""

    run_id: Optional[str] = None
    """Unique identifier for the run."""

    run_name: Optional[str] = None
    """The name of the run."""

    run_uuid: Optional[str] = None
    """[Deprecated, use run_id instead] Unique identifier for the run. This field will be removed in a
    future MLflow version."""

    start_time: Optional[int] = None
    """Unix timestamp of when the run started in milliseconds."""

    status: Optional[RunInfoStatus] = None
    """Current status of the run."""

    user_id: Optional[str] = None
    """User who initiated the run. This field is deprecated as of MLflow 1.0, and will be removed in a
    future MLflow release. Use 'mlflow.user' tag instead."""

    def as_dict(self) -> dict:
        """Serializes the RunInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.artifact_uri is not None:
            body["artifact_uri"] = self.artifact_uri
        if self.end_time is not None:
            body["end_time"] = self.end_time
        if self.experiment_id is not None:
            body["experiment_id"] = self.experiment_id
        if self.lifecycle_stage is not None:
            body["lifecycle_stage"] = self.lifecycle_stage
        if self.run_id is not None:
            body["run_id"] = self.run_id
        if self.run_name is not None:
            body["run_name"] = self.run_name
        if self.run_uuid is not None:
            body["run_uuid"] = self.run_uuid
        if self.start_time is not None:
            body["start_time"] = self.start_time
        if self.status is not None:
            body["status"] = self.status.value
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RunInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.artifact_uri is not None:
            body["artifact_uri"] = self.artifact_uri
        if self.end_time is not None:
            body["end_time"] = self.end_time
        if self.experiment_id is not None:
            body["experiment_id"] = self.experiment_id
        if self.lifecycle_stage is not None:
            body["lifecycle_stage"] = self.lifecycle_stage
        if self.run_id is not None:
            body["run_id"] = self.run_id
        if self.run_name is not None:
            body["run_name"] = self.run_name
        if self.run_uuid is not None:
            body["run_uuid"] = self.run_uuid
        if self.start_time is not None:
            body["start_time"] = self.start_time
        if self.status is not None:
            body["status"] = self.status
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RunInfo:
        """Deserializes the RunInfo from a dictionary."""
        return cls(
            artifact_uri=d.get("artifact_uri", None),
            end_time=_int64(d, "end_time"),
            experiment_id=d.get("experiment_id", None),
            lifecycle_stage=d.get("lifecycle_stage", None),
            run_id=d.get("run_id", None),
            run_name=d.get("run_name", None),
            run_uuid=d.get("run_uuid", None),
            start_time=_int64(d, "start_time"),
            status=_enum(d, "status", RunInfoStatus),
            user_id=d.get("user_id", None),
        )


class RunInfoStatus(Enum):
    """Status of a run."""

    FAILED = "FAILED"
    FINISHED = "FINISHED"
    KILLED = "KILLED"
    RUNNING = "RUNNING"
    SCHEDULED = "SCHEDULED"


@dataclass
class RunInputs:
    """Run inputs."""

    dataset_inputs: Optional[List[DatasetInput]] = None
    """Datasets used as inputs to the run."""

    model_inputs: Optional[List[ModelInput]] = None
    """Model inputs to the Run."""

    def as_dict(self) -> dict:
        """Serializes the RunInputs into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dataset_inputs:
            body["dataset_inputs"] = [v.as_dict() for v in self.dataset_inputs]
        if self.model_inputs:
            body["model_inputs"] = [v.as_dict() for v in self.model_inputs]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RunInputs into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dataset_inputs:
            body["dataset_inputs"] = self.dataset_inputs
        if self.model_inputs:
            body["model_inputs"] = self.model_inputs
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RunInputs:
        """Deserializes the RunInputs from a dictionary."""
        return cls(
            dataset_inputs=_repeated_dict(d, "dataset_inputs", DatasetInput),
            model_inputs=_repeated_dict(d, "model_inputs", ModelInput),
        )


@dataclass
class RunTag:
    """Tag for a run."""

    key: Optional[str] = None
    """The tag key."""

    value: Optional[str] = None
    """The tag value."""

    def as_dict(self) -> dict:
        """Serializes the RunTag into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RunTag into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RunTag:
        """Deserializes the RunTag from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


@dataclass
class SawtoothWindow:
    """A sawtooth window served via the hybrid batch + streaming path. The batch pipeline maintains
    daily partial aggregates for the bulk of the window while the streaming pipeline maintains the
    most recent day(s), and serving merges them on read. Same field shape as RollingWindow, but a
    distinct type so the control plane can explicitly identify hybrid (sawtooth) features rather
    than inferring hybrid behavior from window_duration."""

    delay: Optional[Duration] = None
    """Delay is not currently supported for Sawtooth windows."""

    effective_step_duration: Optional[Duration] = None
    """The step in use, resolved when the feature was created. Always populated on read. Features
    created before this field existed report their step_duration, or 24 hours when that is unset."""

    refresh_cutoff_offset: Optional[Duration] = None
    """When serving switches to a step's batch value, relative to the start of that step; before then
    it serves the previous step's. Resolved from effective_step_duration on every read: 18 hours for
    a 24-hour step. Training sets use it to match serving."""

    step_duration: Optional[Duration] = None
    """How often the batch-computed part of the window refreshes. The served window covers between
    window_duration - step_duration and window_duration of data. Must be one of 1h, 2h, 3h, 4h, 6h,
    8h, 12h or 24h, and window_duration must be more than twice the step. Defaults to 24h."""

    step_policy: Optional[SawtoothWindowStepPolicy] = None
    """How the step is chosen. The value is returned exactly as it was sent at creation."""

    window_duration: Optional[Duration] = None
    """The duration of the window. Must be positive and span more than twice the step (two days at the
    default 24h step) when set, so that both the batch (N-1 day) and stale-path (N-2 day) partial
    aggregates are well defined. The duration need not be a whole number of days (e.g. 3 days 15
    minutes is allowed). Absent means lifetime (aggregate over the entity's entire history)."""

    def as_dict(self) -> dict:
        """Serializes the SawtoothWindow into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.delay is not None:
            body["delay"] = self.delay.ToJsonString()
        if self.effective_step_duration is not None:
            body["effective_step_duration"] = self.effective_step_duration.ToJsonString()
        if self.refresh_cutoff_offset is not None:
            body["refresh_cutoff_offset"] = self.refresh_cutoff_offset.ToJsonString()
        if self.step_duration is not None:
            body["step_duration"] = self.step_duration.ToJsonString()
        if self.step_policy is not None:
            body["step_policy"] = self.step_policy.value
        if self.window_duration is not None:
            body["window_duration"] = self.window_duration.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SawtoothWindow into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.delay is not None:
            body["delay"] = self.delay
        if self.effective_step_duration is not None:
            body["effective_step_duration"] = self.effective_step_duration
        if self.refresh_cutoff_offset is not None:
            body["refresh_cutoff_offset"] = self.refresh_cutoff_offset
        if self.step_duration is not None:
            body["step_duration"] = self.step_duration
        if self.step_policy is not None:
            body["step_policy"] = self.step_policy
        if self.window_duration is not None:
            body["window_duration"] = self.window_duration
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SawtoothWindow:
        """Deserializes the SawtoothWindow from a dictionary."""
        return cls(
            delay=_duration(d, "delay"),
            effective_step_duration=_duration(d, "effective_step_duration"),
            refresh_cutoff_offset=_duration(d, "refresh_cutoff_offset"),
            step_duration=_duration(d, "step_duration"),
            step_policy=_enum(d, "step_policy", SawtoothWindowStepPolicy),
            window_duration=_duration(d, "window_duration"),
        )


class SawtoothWindowStepPolicy(Enum):
    """Controls how the sawtooth window's refresh step is selected."""

    AUTO = "AUTO"


class ScalarDataType(Enum):
    """Scalar data types for request-time field definitions. Only flat (non-nested) types are
    supported."""

    BINARY = "BINARY"
    BOOLEAN = "BOOLEAN"
    DATE = "DATE"
    DECIMAL = "DECIMAL"
    DOUBLE = "DOUBLE"
    FLOAT = "FLOAT"
    INTEGER = "INTEGER"
    LONG = "LONG"
    SHORT = "SHORT"
    STRING = "STRING"
    TIMESTAMP = "TIMESTAMP"


@dataclass
class SchemaConfig:
    avro_schema: Optional[str] = None
    """Avro schema in JSON format (https://avro.apache.org/docs/current/specification/)."""

    json_schema: Optional[str] = None
    """Schema of the JSON object in standard IETF JSON schema format (https://json-schema.org/)."""

    proto_schema: Optional[ProtoSchemaSpec] = None
    """Protocol Buffer schema with its payload message name."""

    def as_dict(self) -> dict:
        """Serializes the SchemaConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.avro_schema is not None:
            body["avro_schema"] = self.avro_schema
        if self.json_schema is not None:
            body["json_schema"] = self.json_schema
        if self.proto_schema:
            body["proto_schema"] = self.proto_schema.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SchemaConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.avro_schema is not None:
            body["avro_schema"] = self.avro_schema
        if self.json_schema is not None:
            body["json_schema"] = self.json_schema
        if self.proto_schema:
            body["proto_schema"] = self.proto_schema
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SchemaConfig:
        """Deserializes the SchemaConfig from a dictionary."""
        return cls(
            avro_schema=d.get("avro_schema", None),
            json_schema=d.get("json_schema", None),
            proto_schema=_from_dict(d, "proto_schema", ProtoSchemaSpec),
        )


@dataclass
class SchemaLocator:
    """Schema locator for one side (payload or key) of a message. Identifies which schema to use in the
    schema registry and the serialization format."""

    format: SchemaLocatorFormat
    """Serialization format for this schema."""

    confluent_schema: Optional[SchemaLocatorConfluentSchema] = None
    """Confluent Schema Registry schema locator."""

    def as_dict(self) -> dict:
        """Serializes the SchemaLocator into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.confluent_schema:
            body["confluent_schema"] = self.confluent_schema.as_dict()
        if self.format is not None:
            body["format"] = self.format.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SchemaLocator into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.confluent_schema:
            body["confluent_schema"] = self.confluent_schema
        if self.format is not None:
            body["format"] = self.format
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SchemaLocator:
        """Deserializes the SchemaLocator from a dictionary."""
        return cls(
            confluent_schema=_from_dict(d, "confluent_schema", SchemaLocatorConfluentSchema),
            format=_enum(d, "format", SchemaLocatorFormat),
        )


@dataclass
class SchemaLocatorConfluentSchema:
    """Confluent Schema Registry schema locator. The value to provide for ``subject`` depends on the
    naming strategy configured in your registry:

    - TopicNameStrategy (default): "{topic}-key" or "{topic}-value" e.g. for topic "transactions"
      use "transactions-value" for the payload and "transactions-key" for the key.
    - RecordNameStrategy: the fully-qualified record name e.g. "com.example.Payment" for Avro, the
      bare message name (without package) for Protobuf, or the ``title`` field value for JSON.
    - TopicRecordNameStrategy: "{topic}-{fully-qualified-record-name}" e.g.
      "transactions-com.example.Payment"."""

    subject: str
    """The Confluent schema registry subject name."""

    def as_dict(self) -> dict:
        """Serializes the SchemaLocatorConfluentSchema into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.subject is not None:
            body["subject"] = self.subject
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SchemaLocatorConfluentSchema into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.subject is not None:
            body["subject"] = self.subject
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SchemaLocatorConfluentSchema:
        """Deserializes the SchemaLocatorConfluentSchema from a dictionary."""
        return cls(subject=d.get("subject", None))


class SchemaLocatorFormat(Enum):
    """Supported serialization formats for a schema registry schema."""

    FORMAT_AVRO = "FORMAT_AVRO"
    FORMAT_JSON = "FORMAT_JSON"
    FORMAT_PROTOBUF = "FORMAT_PROTOBUF"


@dataclass
class SchemaRegistryConfig:
    """Configuration for resolving a Stream's schema from an external schema registry (e.g. Confluent)."""

    api_secret_ref: Optional[SecretScopeReference] = None
    """Reference to the schema registry API secret in a Databricks secret scope. Set this only if
    required for authentication for the schema registry."""

    key_schema_locator: Optional[SchemaLocator] = None
    """Schema locator for the message key. Only used for Kafka streams. At least one of
    payload_schema_locator or key_schema_locator must be set."""

    payload_schema_locator: Optional[SchemaLocator] = None
    """Schema locator for the message payload. For Kafka this is the value. At least one of
    payload_schema_locator or key_schema_locator must be set."""

    uc_connection: Optional[str] = None
    """A Schema Registry UC Connection object."""

    def as_dict(self) -> dict:
        """Serializes the SchemaRegistryConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.api_secret_ref:
            body["api_secret_ref"] = self.api_secret_ref.as_dict()
        if self.key_schema_locator:
            body["key_schema_locator"] = self.key_schema_locator.as_dict()
        if self.payload_schema_locator:
            body["payload_schema_locator"] = self.payload_schema_locator.as_dict()
        if self.uc_connection is not None:
            body["uc_connection"] = self.uc_connection
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SchemaRegistryConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.api_secret_ref:
            body["api_secret_ref"] = self.api_secret_ref
        if self.key_schema_locator:
            body["key_schema_locator"] = self.key_schema_locator
        if self.payload_schema_locator:
            body["payload_schema_locator"] = self.payload_schema_locator
        if self.uc_connection is not None:
            body["uc_connection"] = self.uc_connection
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SchemaRegistryConfig:
        """Deserializes the SchemaRegistryConfig from a dictionary."""
        return cls(
            api_secret_ref=_from_dict(d, "api_secret_ref", SecretScopeReference),
            key_schema_locator=_from_dict(d, "key_schema_locator", SchemaLocator),
            payload_schema_locator=_from_dict(d, "payload_schema_locator", SchemaLocator),
            uc_connection=d.get("uc_connection", None),
        )


@dataclass
class SdpSource:
    """A Spark Declarative Pipeline (SDP) data source."""

    dataframe_schema: Optional[str] = None
    """Schema of the resulting dataframe after transformations, in Spark StructType JSON format (from
    df.schema.json()). Required if transformation_sql is specified. Example:
    {"type":"struct","fields":[{"name":"col_a","type":"integer","nullable":true,"metadata":{}},{"name":"col_c","type":"integer","nullable":true,"metadata":{}}]}"""

    date_partition: Optional[DatePartition] = None
    """Optional date or ingestion-time pruning configuration for the output table. Exact event-time
    filters still apply. Retained even before the output table exists. Partition/event-time skew
    must be within the source's settling delay."""

    filter_condition: Optional[str] = None
    """Single WHERE clause to filter the pipeline's output table before applying transformations. Will
    be row-wise evaluated, so should only include conditionals and projections."""

    input_tables: Optional[List[str]] = None
    """The full three-part names of the tables the pipeline reads from. Required to materialize this
    feature with a TableTrigger, which starts a run when these tables update. Each table must exist
    when the feature is created. Feature Store doesn't confirm that the pipeline reads from these
    tables. At most 25 tables."""

    output_table: Optional[str] = None
    """The full three-part (catalog, schema, table) name of the pipeline's output table to read from.
    The table doesn't need to exist until the pipeline first runs. Required."""

    pipeline_id: Optional[str] = None
    """The ID of the Spark Declarative Pipeline that Feature Store runs to produce this source, before
    each materialization or backfill. The pipeline must already exist when the feature is created,
    and you need CAN_RUN, CAN_MANAGE, or owner permission on it. It doesn't need to have run yet.
    Deleting the feature doesn't delete the pipeline. If the pipeline is deleted, this field reads
    back empty. Required."""

    pipeline_state: Optional[SdpSourceState] = None
    """State tracking pipeline execution and output table validation. PENDING until the pipeline has
    run at least once and created the output table; then RESOLVED on success, or ERROR on failure."""

    transformation_sql: Optional[str] = None
    """A single SQL SELECT expression applied after filter_condition. Should contain all the columns
    needed (eg. "SELECT *, col_a + col_b AS col_c FROM x.y.z WHERE col_a > 0" would have
    ``transformation_sql`` "*, col_a + col_b AS col_c") If transformation_sql is not provided, all
    columns of the pipeline's output table are present in the DataSource dataframe."""

    def as_dict(self) -> dict:
        """Serializes the SdpSource into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dataframe_schema is not None:
            body["dataframe_schema"] = self.dataframe_schema
        if self.date_partition:
            body["date_partition"] = self.date_partition.as_dict()
        if self.filter_condition is not None:
            body["filter_condition"] = self.filter_condition
        if self.input_tables:
            body["input_tables"] = [v for v in self.input_tables]
        if self.output_table is not None:
            body["output_table"] = self.output_table
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.pipeline_state is not None:
            body["pipeline_state"] = self.pipeline_state.value
        if self.transformation_sql is not None:
            body["transformation_sql"] = self.transformation_sql
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SdpSource into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dataframe_schema is not None:
            body["dataframe_schema"] = self.dataframe_schema
        if self.date_partition:
            body["date_partition"] = self.date_partition
        if self.filter_condition is not None:
            body["filter_condition"] = self.filter_condition
        if self.input_tables:
            body["input_tables"] = self.input_tables
        if self.output_table is not None:
            body["output_table"] = self.output_table
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.pipeline_state is not None:
            body["pipeline_state"] = self.pipeline_state
        if self.transformation_sql is not None:
            body["transformation_sql"] = self.transformation_sql
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SdpSource:
        """Deserializes the SdpSource from a dictionary."""
        return cls(
            dataframe_schema=d.get("dataframe_schema", None),
            date_partition=_from_dict(d, "date_partition", DatePartition),
            filter_condition=d.get("filter_condition", None),
            input_tables=d.get("input_tables", None),
            output_table=d.get("output_table", None),
            pipeline_id=d.get("pipeline_id", None),
            pipeline_state=_enum(d, "pipeline_state", SdpSourceState),
            transformation_sql=d.get("transformation_sql", None),
        )


class SdpSourceState(Enum):
    """State of the SDP source relative to pipeline execution and output table validation."""

    ERROR = "ERROR"
    PENDING = "PENDING"
    RESOLVED = "RESOLVED"


@dataclass
class SearchExperimentsResponse:
    experiments: Optional[List[Experiment]] = None
    """Experiments that match the search criteria"""

    next_page_token: Optional[str] = None
    """Token that can be used to retrieve the next page of experiments. An empty token means that no
    more experiments are available for retrieval."""

    def as_dict(self) -> dict:
        """Serializes the SearchExperimentsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.experiments:
            body["experiments"] = [v.as_dict() for v in self.experiments]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SearchExperimentsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.experiments:
            body["experiments"] = self.experiments
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SearchExperimentsResponse:
        """Deserializes the SearchExperimentsResponse from a dictionary."""
        return cls(
            experiments=_repeated_dict(d, "experiments", Experiment), next_page_token=d.get("next_page_token", None)
        )


@dataclass
class SearchIssuesResponse:
    """One page of SearchIssues results."""

    issues: Optional[List[Issue]] = None
    """The page's Issues, in the requested order."""

    next_page_token: Optional[str] = None
    """Absent on the last page."""

    total_size: Optional[int] = None
    """Exact number of matching Issues."""

    def as_dict(self) -> dict:
        """Serializes the SearchIssuesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.issues:
            body["issues"] = [v.as_dict() for v in self.issues]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.total_size is not None:
            body["total_size"] = self.total_size
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SearchIssuesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.issues:
            body["issues"] = self.issues
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.total_size is not None:
            body["total_size"] = self.total_size
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SearchIssuesResponse:
        """Deserializes the SearchIssuesResponse from a dictionary."""
        return cls(
            issues=_repeated_dict(d, "issues", Issue),
            next_page_token=d.get("next_page_token", None),
            total_size=d.get("total_size", None),
        )


@dataclass
class SearchLoggedModelsDataset:
    dataset_name: str
    """The name of the dataset."""

    dataset_digest: Optional[str] = None
    """The digest of the dataset."""

    def as_dict(self) -> dict:
        """Serializes the SearchLoggedModelsDataset into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dataset_digest is not None:
            body["dataset_digest"] = self.dataset_digest
        if self.dataset_name is not None:
            body["dataset_name"] = self.dataset_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SearchLoggedModelsDataset into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dataset_digest is not None:
            body["dataset_digest"] = self.dataset_digest
        if self.dataset_name is not None:
            body["dataset_name"] = self.dataset_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SearchLoggedModelsDataset:
        """Deserializes the SearchLoggedModelsDataset from a dictionary."""
        return cls(dataset_digest=d.get("dataset_digest", None), dataset_name=d.get("dataset_name", None))


@dataclass
class SearchLoggedModelsOrderBy:
    field_name: str
    """The name of the field to order by, e.g. "metrics.accuracy"."""

    ascending: Optional[bool] = None
    """Whether the search results order is ascending or not."""

    dataset_digest: Optional[str] = None
    """If ``field_name`` refers to a metric, this field specifies the digest of the dataset associated
    with the metric. Only metrics associated with the specified dataset name and digest will be
    considered for ordering. This field may only be set if ``dataset_name`` is also set."""

    dataset_name: Optional[str] = None
    """If ``field_name`` refers to a metric, this field specifies the name of the dataset associated
    with the metric. Only metrics associated with the specified dataset name will be considered for
    ordering. This field may only be set if ``field_name`` refers to a metric."""

    def as_dict(self) -> dict:
        """Serializes the SearchLoggedModelsOrderBy into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.ascending is not None:
            body["ascending"] = self.ascending
        if self.dataset_digest is not None:
            body["dataset_digest"] = self.dataset_digest
        if self.dataset_name is not None:
            body["dataset_name"] = self.dataset_name
        if self.field_name is not None:
            body["field_name"] = self.field_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SearchLoggedModelsOrderBy into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.ascending is not None:
            body["ascending"] = self.ascending
        if self.dataset_digest is not None:
            body["dataset_digest"] = self.dataset_digest
        if self.dataset_name is not None:
            body["dataset_name"] = self.dataset_name
        if self.field_name is not None:
            body["field_name"] = self.field_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SearchLoggedModelsOrderBy:
        """Deserializes the SearchLoggedModelsOrderBy from a dictionary."""
        return cls(
            ascending=d.get("ascending", None),
            dataset_digest=d.get("dataset_digest", None),
            dataset_name=d.get("dataset_name", None),
            field_name=d.get("field_name", None),
        )


@dataclass
class SearchLoggedModelsResponse:
    models: Optional[List[LoggedModel]] = None
    """Logged models that match the search criteria."""

    next_page_token: Optional[str] = None
    """The token that can be used to retrieve the next page of logged models."""

    def as_dict(self) -> dict:
        """Serializes the SearchLoggedModelsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.models:
            body["models"] = [v.as_dict() for v in self.models]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SearchLoggedModelsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.models:
            body["models"] = self.models
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SearchLoggedModelsResponse:
        """Deserializes the SearchLoggedModelsResponse from a dictionary."""
        return cls(models=_repeated_dict(d, "models", LoggedModel), next_page_token=d.get("next_page_token", None))


@dataclass
class SearchModelVersionsResponse:
    model_versions: Optional[List[ModelVersion]] = None
    """Model versions that match the search filter."""

    next_page_token: Optional[str] = None
    """Pagination token to request next page of models for the same search query."""

    def as_dict(self) -> dict:
        """Serializes the SearchModelVersionsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model_versions:
            body["model_versions"] = [v.as_dict() for v in self.model_versions]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SearchModelVersionsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model_versions:
            body["model_versions"] = self.model_versions
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SearchModelVersionsResponse:
        """Deserializes the SearchModelVersionsResponse from a dictionary."""
        return cls(
            model_versions=_repeated_dict(d, "model_versions", ModelVersion),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class SearchModelsResponse:
    next_page_token: Optional[str] = None
    """Pagination token to request the next page of models."""

    registered_models: Optional[List[Model]] = None
    """Registered Models that match the search criteria."""

    def as_dict(self) -> dict:
        """Serializes the SearchModelsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.registered_models:
            body["registered_models"] = [v.as_dict() for v in self.registered_models]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SearchModelsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.registered_models:
            body["registered_models"] = self.registered_models
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SearchModelsResponse:
        """Deserializes the SearchModelsResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            registered_models=_repeated_dict(d, "registered_models", Model),
        )


@dataclass
class SearchRunsResponse:
    next_page_token: Optional[str] = None
    """Token for the next page of runs."""

    runs: Optional[List[Run]] = None
    """Runs that match the search criteria."""

    def as_dict(self) -> dict:
        """Serializes the SearchRunsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.runs:
            body["runs"] = [v.as_dict() for v in self.runs]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SearchRunsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.runs:
            body["runs"] = self.runs
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SearchRunsResponse:
        """Deserializes the SearchRunsResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), runs=_repeated_dict(d, "runs", Run))


@dataclass
class SecondaryKeys:
    """Returns the values of one entity column that an upstream Feature has stored for the request's
    other entity columns, as an array. For example, given a Feature with entities (user_id, ad_id),
    returns the ad_ids stored for the requested user_id. The Feature's source must be a
    FeatureViewSource that includes ``feature``."""

    feature: FeatureReference
    """The upstream Feature whose stored keys are selected."""

    key: str
    """The entity column of the upstream Feature to return values for. It is not supplied by the
    request."""

    max_keys: int
    """Maximum number of keys to return per entity, in primary key order. Must not exceed the workspace
    limit."""

    def as_dict(self) -> dict:
        """Serializes the SecondaryKeys into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.feature:
            body["feature"] = self.feature.as_dict()
        if self.key is not None:
            body["key"] = self.key
        if self.max_keys is not None:
            body["max_keys"] = self.max_keys
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SecondaryKeys into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.feature:
            body["feature"] = self.feature
        if self.key is not None:
            body["key"] = self.key
        if self.max_keys is not None:
            body["max_keys"] = self.max_keys
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SecondaryKeys:
        """Deserializes the SecondaryKeys from a dictionary."""
        return cls(
            feature=_from_dict(d, "feature", FeatureReference), key=d.get("key", None), max_keys=_int64(d, "max_keys")
        )


@dataclass
class SecretScopeReference:
    """Reference to an entry in a Databricks secret scope."""

    scope: str
    """The Databricks secret scope name."""

    key: str
    """The key within the scope."""

    def as_dict(self) -> dict:
        """Serializes the SecretScopeReference into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.scope is not None:
            body["scope"] = self.scope
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SecretScopeReference into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.scope is not None:
            body["scope"] = self.scope
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SecretScopeReference:
        """Deserializes the SecretScopeReference from a dictionary."""
        return cls(key=d.get("key", None), scope=d.get("scope", None))


@dataclass
class SetExperimentTagResponse:
    def as_dict(self) -> dict:
        """Serializes the SetExperimentTagResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SetExperimentTagResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SetExperimentTagResponse:
        """Deserializes the SetExperimentTagResponse from a dictionary."""
        return cls()


@dataclass
class SetLoggedModelTagsResponse:
    def as_dict(self) -> dict:
        """Serializes the SetLoggedModelTagsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SetLoggedModelTagsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SetLoggedModelTagsResponse:
        """Deserializes the SetLoggedModelTagsResponse from a dictionary."""
        return cls()


@dataclass
class SetModelTagResponse:
    def as_dict(self) -> dict:
        """Serializes the SetModelTagResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SetModelTagResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SetModelTagResponse:
        """Deserializes the SetModelTagResponse from a dictionary."""
        return cls()


@dataclass
class SetModelVersionTagResponse:
    def as_dict(self) -> dict:
        """Serializes the SetModelVersionTagResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SetModelVersionTagResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SetModelVersionTagResponse:
        """Deserializes the SetModelVersionTagResponse from a dictionary."""
        return cls()


@dataclass
class SetTagResponse:
    def as_dict(self) -> dict:
        """Serializes the SetTagResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SetTagResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SetTagResponse:
        """Deserializes the SetTagResponse from a dictionary."""
        return cls()


@dataclass
class SlidingWindow:
    slide_duration: str
    """The slide duration (interval by which windows advance, must be positive and less than duration)."""

    delay: Optional[Duration] = None
    """Non-negative analytic lag that evaluates the window this far in the past. Use this for timing
    variations unrelated to source lateness, such as a 30-day count as of one week ago. If unset,
    the analytic lag is zero. It composes with source.lateness when both are set."""

    offset: Optional[Duration] = None
    """Non-negative phase shift from the default midnight UTC alignment. For example, offset=22h on a
    24h slide produces boundaries at 22:00 UTC (17:00 New York in standard time) instead of midnight
    UTC. If unset, the offset is zero. Must be shorter than slide_duration (and therefore
    window_duration)."""

    window_duration: Optional[str] = None
    """The duration of the sliding window. Must be positive when set; absent means lifetime (aggregate
    over the entity's entire history)."""

    def as_dict(self) -> dict:
        """Serializes the SlidingWindow into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.delay is not None:
            body["delay"] = self.delay.ToJsonString()
        if self.offset is not None:
            body["offset"] = self.offset.ToJsonString()
        if self.slide_duration is not None:
            body["slide_duration"] = self.slide_duration
        if self.window_duration is not None:
            body["window_duration"] = self.window_duration
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SlidingWindow into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.delay is not None:
            body["delay"] = self.delay
        if self.offset is not None:
            body["offset"] = self.offset
        if self.slide_duration is not None:
            body["slide_duration"] = self.slide_duration
        if self.window_duration is not None:
            body["window_duration"] = self.window_duration
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SlidingWindow:
        """Deserializes the SlidingWindow from a dictionary."""
        return cls(
            delay=_duration(d, "delay"),
            offset=_duration(d, "offset"),
            slide_duration=d.get("slide_duration", None),
            window_duration=d.get("window_duration", None),
        )


class SortOrder(Enum):
    """The direction of the ordering."""

    ASCENDING = "ASCENDING"
    DESCENDING = "DESCENDING"


@dataclass
class SourceLateness:
    """Configures when event-time data from this source is considered complete for a Feature."""

    settling_delay: Optional[Duration] = None
    """Non-negative time to wait after a window ends before treating its source data as complete.
    Training shifts the eligible evaluation time backwards by this duration so it does not join data
    that would still have been settling online. Materialization waits for the duration to elapse
    before publishing the window. If unset, source data is considered settled immediately."""

    def as_dict(self) -> dict:
        """Serializes the SourceLateness into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.settling_delay is not None:
            body["settling_delay"] = self.settling_delay.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SourceLateness into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.settling_delay is not None:
            body["settling_delay"] = self.settling_delay
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SourceLateness:
        """Deserializes the SourceLateness from a dictionary."""
        return cls(settling_delay=_duration(d, "settling_delay"))


class Status(Enum):
    """The status of the model version. Valid values are:

    - ``PENDING_REGISTRATION``: Request to register a new model version is pending as server
      performs background tasks.
    - ``FAILED_REGISTRATION``: Request to register a new model version has failed.
    - ``READY``: Model version is ready for use."""

    FAILED_REGISTRATION = "FAILED_REGISTRATION"
    PENDING_REGISTRATION = "PENDING_REGISTRATION"
    READY = "READY"


@dataclass
class StddevPopFunction:
    """Computes the population standard deviation."""

    input: str
    """The input column from which the population standard deviation is computed. For Kafka sources,
    use dot-prefixed path notation (e.g., "value.amount"). For nested fields, the leaf node name is
    used. Colon-prefixed notation (e.g., "value:amount") is supported for backwards compatibility
    but is deprecated; migrate to dot notation."""

    def as_dict(self) -> dict:
        """Serializes the StddevPopFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StddevPopFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StddevPopFunction:
        """Deserializes the StddevPopFunction from a dictionary."""
        return cls(input=d.get("input", None))


@dataclass
class StddevSampFunction:
    """Computes the sample standard deviation."""

    input: str
    """The input column from which the sample standard deviation is computed."""

    def as_dict(self) -> dict:
        """Serializes the StddevSampFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StddevSampFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StddevSampFunction:
        """Deserializes the StddevSampFunction from a dictionary."""
        return cls(input=d.get("input", None))


@dataclass
class Stream:
    """A Stream is a governed UC entity representing an external streaming data source. The
    source_config field determines the streaming platform source (e.g. Kafka, Kinesis)."""

    name: str
    """Full three-part (catalog.schema.stream) name of the stream."""

    source_config: StreamSourceConfig
    """Source-specific configuration. Determines the streaming platform source."""

    connection_config: StreamConnectionConfig
    """Specifies how to connect and authenticate to the stream platform."""

    schema_config: StreamSchemaConfig
    """Schema definitions for the stream, provided either directly on the Stream or resolved from an
    external schema registry through a UC Connection."""

    ingestion_config: IngestionConfig
    """Configuration for streaming data ingestion: the managed table storing an offline copy of forward
    fill data and optional historical backfill."""

    browse_only: Optional[bool] = None
    """Indicates whether the principal is limited to retrieving metadata for the associated object
    through the BROWSE privilege when include_browse is enabled in the request."""

    create_time: Optional[Timestamp] = None
    """Time at which this Stream was created."""

    created_by: Optional[str] = None
    """Username of the Stream creator."""

    description: Optional[str] = None
    """User-provided description."""

    excluded_columns: Optional[List[str]] = None
    """Column paths (dot notation, e.g. "value.email" for Kafka) to drop. A path may reference a
    struct, in which case all of its nested fields are dropped (e.g. "value.address" drops
    "value.address.city" and "value.address.zip"). These columns are not written to the ingestion
    table and cannot be referenced by any feature. They are dropped from ingestion, backfill, and
    materialization. For direct schemas, each column must exist in the relevant key or payload
    schema. With a schema registry, a column can be excluded before it exists. A column cannot also
    be a deduplication column in the ingestion_config."""

    record_type_filter: Optional[str] = None
    """Optional SQL predicate to filter which record types from a streaming channel (e.g. a topic for
    Kafka) belong to this Stream. Events that do not match are not written to the ingestion table
    and are not used in materialization. Example: "value.event_type = 'transaction'"."""

    update_time: Optional[Timestamp] = None
    """Time at which this Stream was last modified."""

    updated_by: Optional[str] = None
    """Username of user who last modified the Stream."""

    def as_dict(self) -> dict:
        """Serializes the Stream into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.connection_config:
            body["connection_config"] = self.connection_config.as_dict()
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.description is not None:
            body["description"] = self.description
        if self.excluded_columns:
            body["excluded_columns"] = [v for v in self.excluded_columns]
        if self.ingestion_config:
            body["ingestion_config"] = self.ingestion_config.as_dict()
        if self.name is not None:
            body["name"] = self.name
        if self.record_type_filter is not None:
            body["record_type_filter"] = self.record_type_filter
        if self.schema_config:
            body["schema_config"] = self.schema_config.as_dict()
        if self.source_config:
            body["source_config"] = self.source_config.as_dict()
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Stream into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.connection_config:
            body["connection_config"] = self.connection_config
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.description is not None:
            body["description"] = self.description
        if self.excluded_columns:
            body["excluded_columns"] = self.excluded_columns
        if self.ingestion_config:
            body["ingestion_config"] = self.ingestion_config
        if self.name is not None:
            body["name"] = self.name
        if self.record_type_filter is not None:
            body["record_type_filter"] = self.record_type_filter
        if self.schema_config:
            body["schema_config"] = self.schema_config
        if self.source_config:
            body["source_config"] = self.source_config
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Stream:
        """Deserializes the Stream from a dictionary."""
        return cls(
            browse_only=d.get("browse_only", None),
            connection_config=_from_dict(d, "connection_config", StreamConnectionConfig),
            create_time=_timestamp(d, "create_time"),
            created_by=d.get("created_by", None),
            description=d.get("description", None),
            excluded_columns=d.get("excluded_columns", None),
            ingestion_config=_from_dict(d, "ingestion_config", IngestionConfig),
            name=d.get("name", None),
            record_type_filter=d.get("record_type_filter", None),
            schema_config=_from_dict(d, "schema_config", StreamSchemaConfig),
            source_config=_from_dict(d, "source_config", StreamSourceConfig),
            update_time=_timestamp(d, "update_time"),
            updated_by=d.get("updated_by", None),
        )


@dataclass
class StreamArnList:
    """A list of Kinesis stream ARNs to read from."""

    arns: Optional[List[str]] = None
    """Kinesis stream ARNs to read from. For example,
    'arn:aws:kinesis:us-west-2:111122223333:stream/stream-a'."""

    def as_dict(self) -> dict:
        """Serializes the StreamArnList into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.arns:
            body["arns"] = [v for v in self.arns]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StreamArnList into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.arns:
            body["arns"] = self.arns
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StreamArnList:
        """Deserializes the StreamArnList from a dictionary."""
        return cls(arns=d.get("arns", None))


@dataclass
class StreamConnectionConfig:
    """Specifies how to connect and authenticate to the stream platform."""

    direct_mtls_config: Optional[DirectMtlsConfig] = None
    """Direct mTLS configuration for stream platform access."""

    uc_connection_name: Optional[str] = None
    """Name of an existing UC Connection for stream platform access. Must be the correct type for the
    streaming platform (e.g. a Kafka Connection for a Kafka Stream, or a Kinesis Connection for a
    Kinesis Stream)."""

    def as_dict(self) -> dict:
        """Serializes the StreamConnectionConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.direct_mtls_config:
            body["direct_mtls_config"] = self.direct_mtls_config.as_dict()
        if self.uc_connection_name is not None:
            body["uc_connection_name"] = self.uc_connection_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StreamConnectionConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.direct_mtls_config:
            body["direct_mtls_config"] = self.direct_mtls_config
        if self.uc_connection_name is not None:
            body["uc_connection_name"] = self.uc_connection_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StreamConnectionConfig:
        """Deserializes the StreamConnectionConfig from a dictionary."""
        return cls(
            direct_mtls_config=_from_dict(d, "direct_mtls_config", DirectMtlsConfig),
            uc_connection_name=d.get("uc_connection_name", None),
        )


@dataclass
class StreamNameList:
    """A list of Kinesis stream names to read from."""

    names: Optional[List[str]] = None
    """Kinesis stream names to read from."""

    def as_dict(self) -> dict:
        """Serializes the StreamNameList into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.names:
            body["names"] = [v for v in self.names]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StreamNameList into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.names:
            body["names"] = self.names
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StreamNameList:
        """Deserializes the StreamNameList from a dictionary."""
        return cls(names=d.get("names", None))


@dataclass
class StreamSchemaConfig:
    """Schema definitions for the stream. Feature store supports both direct schemas and schema
    registries."""

    direct_schemas: Optional[DirectSchemas] = None
    """Schema definitions provided directly on the Stream."""

    schema_registry_config: Optional[SchemaRegistryConfig] = None
    """Resolve schemas from an external schema registry."""

    def as_dict(self) -> dict:
        """Serializes the StreamSchemaConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.direct_schemas:
            body["direct_schemas"] = self.direct_schemas.as_dict()
        if self.schema_registry_config:
            body["schema_registry_config"] = self.schema_registry_config.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StreamSchemaConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.direct_schemas:
            body["direct_schemas"] = self.direct_schemas
        if self.schema_registry_config:
            body["schema_registry_config"] = self.schema_registry_config
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StreamSchemaConfig:
        """Deserializes the StreamSchemaConfig from a dictionary."""
        return cls(
            direct_schemas=_from_dict(d, "direct_schemas", DirectSchemas),
            schema_registry_config=_from_dict(d, "schema_registry_config", SchemaRegistryConfig),
        )


@dataclass
class StreamSource:
    """A Stream entity used as a data source for a feature."""

    full_name: str
    """Three-part full name of the Stream (catalog.schema.stream)."""

    dataframe_schema: Optional[str] = None
    """Schema of the resulting dataframe after transformations, in Spark StructType JSON format (from
    df.schema.json()). Any subsequent functions operate against this dataframe."""

    date_partition: Optional[DatePartition] = None
    """Optional date or ingestion-time pruning configuration. Exact event-time filters still apply.
    Partition/event-time skew must be within the source's settling delay."""

    filter_condition: Optional[str] = None
    """The filter condition applied to the source data before aggregation."""

    transformation_sql: Optional[str] = None
    """The pipeline runs these SQL statements immediately after conversion into the schema specified on
    the Stream object."""

    def as_dict(self) -> dict:
        """Serializes the StreamSource into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dataframe_schema is not None:
            body["dataframe_schema"] = self.dataframe_schema
        if self.date_partition:
            body["date_partition"] = self.date_partition.as_dict()
        if self.filter_condition is not None:
            body["filter_condition"] = self.filter_condition
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.transformation_sql is not None:
            body["transformation_sql"] = self.transformation_sql
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StreamSource into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dataframe_schema is not None:
            body["dataframe_schema"] = self.dataframe_schema
        if self.date_partition:
            body["date_partition"] = self.date_partition
        if self.filter_condition is not None:
            body["filter_condition"] = self.filter_condition
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.transformation_sql is not None:
            body["transformation_sql"] = self.transformation_sql
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StreamSource:
        """Deserializes the StreamSource from a dictionary."""
        return cls(
            dataframe_schema=d.get("dataframe_schema", None),
            date_partition=_from_dict(d, "date_partition", DatePartition),
            filter_condition=d.get("filter_condition", None),
            full_name=d.get("full_name", None),
            transformation_sql=d.get("transformation_sql", None),
        )


@dataclass
class StreamSourceConfig:
    """Source-specific configuration. Determines the streaming platform source."""

    kafka_stream_config: Optional[KafkaStreamConfig] = None
    """Configuration for Apache Kafka streams."""

    kinesis_stream_config: Optional[KinesisStreamConfig] = None
    """Configuration for AWS Kinesis Data Streams."""

    def as_dict(self) -> dict:
        """Serializes the StreamSourceConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.kafka_stream_config:
            body["kafka_stream_config"] = self.kafka_stream_config.as_dict()
        if self.kinesis_stream_config:
            body["kinesis_stream_config"] = self.kinesis_stream_config.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StreamSourceConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.kafka_stream_config:
            body["kafka_stream_config"] = self.kafka_stream_config
        if self.kinesis_stream_config:
            body["kinesis_stream_config"] = self.kinesis_stream_config
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StreamSourceConfig:
        """Deserializes the StreamSourceConfig from a dictionary."""
        return cls(
            kafka_stream_config=_from_dict(d, "kafka_stream_config", KafkaStreamConfig),
            kinesis_stream_config=_from_dict(d, "kinesis_stream_config", KinesisStreamConfig),
        )


@dataclass
class StreamingMode:
    """The streaming mode configuration for a streaming materialization pipeline."""

    freshness_target: Optional[str] = None
    """The desired data freshness for feature materialization, expressed as a duration string (e.g. "1
    minute")."""

    max_rows_per_second: Optional[int] = None
    """Maximum rows per second written to the online store by this feature's streaming flow. Unset
    means no cap. Rolling-window and sawtooth-window aggregation features support it on their
    streaming leg; column-selection features do not. Materialized features which are computed
    together use the smallest value set among them."""

    mode: Optional[StreamingModeStreamingModeType] = None
    """The type of streaming mode used by the materialization pipeline."""

    shuffle_partitions: Optional[int] = None
    """Number of shuffle partitions for streaming materialization of this feature. Higher values
    process high-throughput features with more parallelism at higher compute cost. Materialized
    features which are computed together will use the largest value set among them."""

    def as_dict(self) -> dict:
        """Serializes the StreamingMode into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.freshness_target is not None:
            body["freshness_target"] = self.freshness_target
        if self.max_rows_per_second is not None:
            body["max_rows_per_second"] = self.max_rows_per_second
        if self.mode is not None:
            body["mode"] = self.mode.value
        if self.shuffle_partitions is not None:
            body["shuffle_partitions"] = self.shuffle_partitions
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StreamingMode into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.freshness_target is not None:
            body["freshness_target"] = self.freshness_target
        if self.max_rows_per_second is not None:
            body["max_rows_per_second"] = self.max_rows_per_second
        if self.mode is not None:
            body["mode"] = self.mode
        if self.shuffle_partitions is not None:
            body["shuffle_partitions"] = self.shuffle_partitions
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StreamingMode:
        """Deserializes the StreamingMode from a dictionary."""
        return cls(
            freshness_target=d.get("freshness_target", None),
            max_rows_per_second=d.get("max_rows_per_second", None),
            mode=_enum(d, "mode", StreamingModeStreamingModeType),
            shuffle_partitions=d.get("shuffle_partitions", None),
        )


class StreamingModeStreamingModeType(Enum):
    STREAMING_MODE_TYPE_MBM = "STREAMING_MODE_TYPE_MBM"
    STREAMING_MODE_TYPE_RTM = "STREAMING_MODE_TYPE_RTM"


@dataclass
class SubscriptionMode:
    """Deprecated: Use KafkaSubscriptionMode instead."""

    assign: Optional[str] = None
    """A JSON string that contains the specific topic-partitions to consume from. For example, for
    '{"topicA":[0,1],"topicB":[2,4]}', topicA's 0'th and 1st partitions will be consumed from."""

    subscribe: Optional[str] = None
    """A comma-separated list of Kafka topics to read from. For example, 'topicA,topicB,topicC'."""

    subscribe_pattern: Optional[str] = None
    """A regular expression matching topics to subscribe to. For example, 'topic.*' will subscribe to
    all topics starting with 'topic'."""

    def as_dict(self) -> dict:
        """Serializes the SubscriptionMode into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.assign is not None:
            body["assign"] = self.assign
        if self.subscribe is not None:
            body["subscribe"] = self.subscribe
        if self.subscribe_pattern is not None:
            body["subscribe_pattern"] = self.subscribe_pattern
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SubscriptionMode into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.assign is not None:
            body["assign"] = self.assign
        if self.subscribe is not None:
            body["subscribe"] = self.subscribe
        if self.subscribe_pattern is not None:
            body["subscribe_pattern"] = self.subscribe_pattern
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SubscriptionMode:
        """Deserializes the SubscriptionMode from a dictionary."""
        return cls(
            assign=d.get("assign", None),
            subscribe=d.get("subscribe", None),
            subscribe_pattern=d.get("subscribe_pattern", None),
        )


@dataclass
class SumFunction:
    """Computes the sum of values."""

    input: str
    """The input column from which the sum is computed. For Kafka sources, use dot-prefixed path
    notation (e.g., "value.amount"). For nested fields, the leaf node name is used. Colon-prefixed
    notation (e.g., "value:amount") is supported for backwards compatibility but is deprecated;
    migrate to dot notation."""

    def as_dict(self) -> dict:
        """Serializes the SumFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SumFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SumFunction:
        """Deserializes the SumFunction from a dictionary."""
        return cls(input=d.get("input", None))


@dataclass
class TableTrigger:
    """A trigger that starts batch materialization when the feature's source table changes: a
    DeltaTableSource's table, or an SdpSource's input_tables."""

    condition: Optional[TableTriggerTableTriggerCondition] = None
    """Which source table updates trigger a materialization run. If not set, any source table update
    triggers a run."""

    min_time_between_triggers: Optional[Duration] = None
    """The minimum time between two triggered runs, so a frequently updated source table does not
    trigger runs too often. If not set, a feature with a sliding window uses half its slide_duration
    and a feature with a tumbling window uses half its window_duration, clamped to between 5 minutes
    and 1 hour. Other features have no minimum."""

    paused: Optional[bool] = None
    """Whether automatic materialization is paused. Defaults to ``false``. Supported only for
    materializations in a materialization set. Use the ``UpdateMaterializationSet`` API to pause or
    resume the set.
    
    Pausing does not cancel running or queued runs. Runs can still be triggered through the
    ``TriggerMaterializationSet`` API. Resuming does not submit a run. Creating a paused
    materialization skips its initial run."""

    wait_after_last_change: Optional[Duration] = None
    """How long the source table must go without updates before a run starts, so a series of updates
    settles before the run. If not set, a run starts as soon as the source table updates."""

    def as_dict(self) -> dict:
        """Serializes the TableTrigger into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.condition is not None:
            body["condition"] = self.condition.value
        if self.min_time_between_triggers is not None:
            body["min_time_between_triggers"] = self.min_time_between_triggers.ToJsonString()
        if self.paused is not None:
            body["paused"] = self.paused
        if self.wait_after_last_change is not None:
            body["wait_after_last_change"] = self.wait_after_last_change.ToJsonString()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TableTrigger into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.condition is not None:
            body["condition"] = self.condition
        if self.min_time_between_triggers is not None:
            body["min_time_between_triggers"] = self.min_time_between_triggers
        if self.paused is not None:
            body["paused"] = self.paused
        if self.wait_after_last_change is not None:
            body["wait_after_last_change"] = self.wait_after_last_change
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TableTrigger:
        """Deserializes the TableTrigger from a dictionary."""
        return cls(
            condition=_enum(d, "condition", TableTriggerTableTriggerCondition),
            min_time_between_triggers=_duration(d, "min_time_between_triggers"),
            paused=d.get("paused", None),
            wait_after_last_change=_duration(d, "wait_after_last_change"),
        )


class TableTriggerTableTriggerCondition(Enum):
    """Which source table updates trigger a materialization run."""

    TABLE_TRIGGER_CONDITION_ALL_UPDATED = "TABLE_TRIGGER_CONDITION_ALL_UPDATED"
    TABLE_TRIGGER_CONDITION_ANY_UPDATED = "TABLE_TRIGGER_CONDITION_ANY_UPDATED"


@dataclass
class TestRegistryWebhookResponse:
    body: Optional[str] = None
    """Body of the response from the webhook URL"""

    status_code: Optional[int] = None
    """Status code returned by the webhook URL"""

    def as_dict(self) -> dict:
        """Serializes the TestRegistryWebhookResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.body is not None:
            body["body"] = self.body
        if self.status_code is not None:
            body["status_code"] = self.status_code
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TestRegistryWebhookResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.body is not None:
            body["body"] = self.body
        if self.status_code is not None:
            body["status_code"] = self.status_code
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TestRegistryWebhookResponse:
        """Deserializes the TestRegistryWebhookResponse from a dictionary."""
        return cls(body=d.get("body", None), status_code=d.get("status_code", None))


@dataclass
class TimeWindow:
    continuous: Optional[ContinuousWindow] = None

    rolling: Optional[RollingWindow] = None

    sawtooth: Optional[SawtoothWindow] = None
    """A sawtooth window served via the hybrid batch + streaming path."""

    sliding: Optional[SlidingWindow] = None

    start_time: Optional[Timestamp] = None
    """Earliest event-time boundary at which the Feature may emit an output. This gates outputs, not
    the historical inputs read by a window. For example, a 365-day window with start_time=2026-01-01
    begins emitting partial-window values on that date instead of waiting for 365 days of data; a
    lifetime window produces no output before start_time. If unset, tumbling and fixed-duration
    sliding windows first emit at an offset-aligned boundary after a full window can be formed. If
    unset, lifetime sliding windows and rolling windows emit as soon as eligible source data exists.
    For sawtooth windows, start_time must not be later than the time the Feature is created. Not
    supported for rolling windows on Features with a stream source."""

    tumbling: Optional[TumblingWindow] = None

    def as_dict(self) -> dict:
        """Serializes the TimeWindow into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.continuous:
            body["continuous"] = self.continuous.as_dict()
        if self.rolling:
            body["rolling"] = self.rolling.as_dict()
        if self.sawtooth:
            body["sawtooth"] = self.sawtooth.as_dict()
        if self.sliding:
            body["sliding"] = self.sliding.as_dict()
        if self.start_time is not None:
            body["start_time"] = self.start_time.ToJsonString()
        if self.tumbling:
            body["tumbling"] = self.tumbling.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TimeWindow into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.continuous:
            body["continuous"] = self.continuous
        if self.rolling:
            body["rolling"] = self.rolling
        if self.sawtooth:
            body["sawtooth"] = self.sawtooth
        if self.sliding:
            body["sliding"] = self.sliding
        if self.start_time is not None:
            body["start_time"] = self.start_time
        if self.tumbling:
            body["tumbling"] = self.tumbling
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TimeWindow:
        """Deserializes the TimeWindow from a dictionary."""
        return cls(
            continuous=_from_dict(d, "continuous", ContinuousWindow),
            rolling=_from_dict(d, "rolling", RollingWindow),
            sawtooth=_from_dict(d, "sawtooth", SawtoothWindow),
            sliding=_from_dict(d, "sliding", SlidingWindow),
            start_time=_timestamp(d, "start_time"),
            tumbling=_from_dict(d, "tumbling", TumblingWindow),
        )


@dataclass
class TimeseriesColumn:
    name: str
    """The name of the timeseries column. For Kafka sources, use dot-prefixed path notation to
    reference fields within the key or value schema (e.g., "value.event_timestamp"). For nested
    fields, the leaf node name (e.g., "event_timestamp" from "value.event_details.event_timestamp")
    is what will be present in materialized tables and expected to match at query time.
    Colon-prefixed notation (e.g., "value:event_timestamp") is supported for backwards compatibility
    but is deprecated; migrate to dot notation."""

    def as_dict(self) -> dict:
        """Serializes the TimeseriesColumn into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TimeseriesColumn into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TimeseriesColumn:
        """Deserializes the TimeseriesColumn from a dictionary."""
        return cls(name=d.get("name", None))


@dataclass
class TransitionRequest:
    """For activities, this contains the activity recorded for the action. For comments, this contains
    the comment details. For transition requests, this contains the transition request details."""

    available_actions: Optional[List[ActivityAction]] = None
    """Array of actions on the activity allowed for the current viewer."""

    comment: Optional[str] = None
    """User-provided comment associated with the activity, comment, or transition request."""

    creation_timestamp: Optional[int] = None
    """Creation time of the object, as a Unix timestamp in milliseconds."""

    to_stage: Optional[str] = None
    """Target stage of the transition (if the activity is stage transition related). Valid values are:
    
    - ``None``: The initial stage of a model version.
    - ``Staging``: Staging or pre-production stage.
    - ``Production``: Production stage.
    - ``Archived``: Archived stage."""

    user_id: Optional[str] = None
    """The username of the user that created the object."""

    def as_dict(self) -> dict:
        """Serializes the TransitionRequest into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.available_actions:
            body["available_actions"] = [v.value for v in self.available_actions]
        if self.comment is not None:
            body["comment"] = self.comment
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.to_stage is not None:
            body["to_stage"] = self.to_stage
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TransitionRequest into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.available_actions:
            body["available_actions"] = self.available_actions
        if self.comment is not None:
            body["comment"] = self.comment
        if self.creation_timestamp is not None:
            body["creation_timestamp"] = self.creation_timestamp
        if self.to_stage is not None:
            body["to_stage"] = self.to_stage
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TransitionRequest:
        """Deserializes the TransitionRequest from a dictionary."""
        return cls(
            available_actions=_repeated_enum(d, "available_actions", ActivityAction),
            comment=d.get("comment", None),
            creation_timestamp=_int64(d, "creation_timestamp"),
            to_stage=d.get("to_stage", None),
            user_id=d.get("user_id", None),
        )


@dataclass
class TransitionStageResponse:
    model_version_databricks: Optional[ModelVersionDatabricks] = None
    """Updated model version"""

    def as_dict(self) -> dict:
        """Serializes the TransitionStageResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model_version_databricks:
            body["model_version_databricks"] = self.model_version_databricks.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TransitionStageResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model_version_databricks:
            body["model_version_databricks"] = self.model_version_databricks
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TransitionStageResponse:
        """Deserializes the TransitionStageResponse from a dictionary."""
        return cls(model_version_databricks=_from_dict(d, "model_version_databricks", ModelVersionDatabricks))


@dataclass
class TriggerMaterializationSetResponse:
    """Result of a successful ``TriggerMaterializationSet`` operation."""

    def as_dict(self) -> dict:
        """Serializes the TriggerMaterializationSetResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TriggerMaterializationSetResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TriggerMaterializationSetResponse:
        """Deserializes the TriggerMaterializationSetResponse from a dictionary."""
        return cls()


@dataclass
class TumblingWindow:
    window_duration: str
    """The duration of each tumbling window (non-overlapping, fixed-duration windows)."""

    delay: Optional[Duration] = None
    """Non-negative analytic lag that evaluates the window this far in the past. Use this for timing
    variations unrelated to source lateness, such as a 30-day count as of one week ago. If unset,
    the analytic lag is zero. It composes with source.lateness when both are set."""

    offset: Optional[Duration] = None
    """Non-negative phase shift from the default midnight UTC alignment. For example, offset=22h on a
    24h window produces boundaries at 22:00 UTC (17:00 New York in standard time) instead of
    midnight UTC. If unset, the offset is zero. Must be shorter than window_duration."""

    def as_dict(self) -> dict:
        """Serializes the TumblingWindow into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.delay is not None:
            body["delay"] = self.delay.ToJsonString()
        if self.offset is not None:
            body["offset"] = self.offset.ToJsonString()
        if self.window_duration is not None:
            body["window_duration"] = self.window_duration
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TumblingWindow into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.delay is not None:
            body["delay"] = self.delay
        if self.offset is not None:
            body["offset"] = self.offset
        if self.window_duration is not None:
            body["window_duration"] = self.window_duration
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TumblingWindow:
        """Deserializes the TumblingWindow from a dictionary."""
        return cls(
            delay=_duration(d, "delay"), offset=_duration(d, "offset"), window_duration=d.get("window_duration", None)
        )


@dataclass
class UcTraceLocation:
    """A Unity Catalog trace storage location. Traces are stored as Delta tables in the specified
    catalog and schema."""

    catalog: str
    """The name of the Unity Catalog catalog."""

    schema: str
    """The name of the Unity Catalog schema within ``catalog``."""

    effective_table_prefix: Optional[str] = None
    """The trace-table prefix actually in effect: ``table_prefix`` if it was set on creation, otherwise
    the server-generated default."""

    table_prefix: Optional[str] = None
    """The prefix for the trace tables, which are named ``{catalog}.{schema}.{table_prefix}_otel_*``.
    May only contain letters, digits, and underscores, and may be at most 238 characters. When
    unset, a server-generated prefix derived from the experiment ID is used and this field stays
    empty on read; the resolved value is always available in ``effective_table_prefix``."""

    def as_dict(self) -> dict:
        """Serializes the UcTraceLocation into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.catalog is not None:
            body["catalog"] = self.catalog
        if self.effective_table_prefix is not None:
            body["effective_table_prefix"] = self.effective_table_prefix
        if self.schema is not None:
            body["schema"] = self.schema
        if self.table_prefix is not None:
            body["table_prefix"] = self.table_prefix
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UcTraceLocation into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.catalog is not None:
            body["catalog"] = self.catalog
        if self.effective_table_prefix is not None:
            body["effective_table_prefix"] = self.effective_table_prefix
        if self.schema is not None:
            body["schema"] = self.schema
        if self.table_prefix is not None:
            body["table_prefix"] = self.table_prefix
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UcTraceLocation:
        """Deserializes the UcTraceLocation from a dictionary."""
        return cls(
            catalog=d.get("catalog", None),
            effective_table_prefix=d.get("effective_table_prefix", None),
            schema=d.get("schema", None),
            table_prefix=d.get("table_prefix", None),
        )


@dataclass
class UpdateCommentResponse:
    comment: Optional[CommentObject] = None
    """Updated comment object"""

    def as_dict(self) -> dict:
        """Serializes the UpdateCommentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.comment:
            body["comment"] = self.comment.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateCommentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.comment:
            body["comment"] = self.comment
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateCommentResponse:
        """Deserializes the UpdateCommentResponse from a dictionary."""
        return cls(comment=_from_dict(d, "comment", CommentObject))


@dataclass
class UpdateExperimentResponse:
    def as_dict(self) -> dict:
        """Serializes the UpdateExperimentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateExperimentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateExperimentResponse:
        """Deserializes the UpdateExperimentResponse from a dictionary."""
        return cls()


@dataclass
class UpdateModelResponse:
    registered_model: Optional[Model] = None

    def as_dict(self) -> dict:
        """Serializes the UpdateModelResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.registered_model:
            body["registered_model"] = self.registered_model.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateModelResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.registered_model:
            body["registered_model"] = self.registered_model
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateModelResponse:
        """Deserializes the UpdateModelResponse from a dictionary."""
        return cls(registered_model=_from_dict(d, "registered_model", Model))


@dataclass
class UpdateModelVersionResponse:
    model_version: Optional[ModelVersion] = None
    """The updated model version."""

    def as_dict(self) -> dict:
        """Serializes the UpdateModelVersionResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model_version:
            body["model_version"] = self.model_version.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateModelVersionResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model_version:
            body["model_version"] = self.model_version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateModelVersionResponse:
        """Deserializes the UpdateModelVersionResponse from a dictionary."""
        return cls(model_version=_from_dict(d, "model_version", ModelVersion))


@dataclass
class UpdateRunResponse:
    run_info: Optional[RunInfo] = None
    """Updated metadata of the run."""

    def as_dict(self) -> dict:
        """Serializes the UpdateRunResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.run_info:
            body["run_info"] = self.run_info.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateRunResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.run_info:
            body["run_info"] = self.run_info
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateRunResponse:
        """Deserializes the UpdateRunResponse from a dictionary."""
        return cls(run_info=_from_dict(d, "run_info", RunInfo))


class UpdateRunStatus(Enum):
    """Status of a run."""

    FAILED = "FAILED"
    FINISHED = "FINISHED"
    KILLED = "KILLED"
    RUNNING = "RUNNING"
    SCHEDULED = "SCHEDULED"


@dataclass
class UpdateWebhookResponse:
    webhook: Optional[RegistryWebhook] = None

    def as_dict(self) -> dict:
        """Serializes the UpdateWebhookResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.webhook:
            body["webhook"] = self.webhook.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateWebhookResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.webhook:
            body["webhook"] = self.webhook
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateWebhookResponse:
        """Deserializes the UpdateWebhookResponse from a dictionary."""
        return cls(webhook=_from_dict(d, "webhook", RegistryWebhook))


@dataclass
class VarPopFunction:
    """Computes the population variance."""

    input: str
    """The input column from which the population variance is computed."""

    def as_dict(self) -> dict:
        """Serializes the VarPopFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the VarPopFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> VarPopFunction:
        """Deserializes the VarPopFunction from a dictionary."""
        return cls(input=d.get("input", None))


@dataclass
class VarSampFunction:
    """Computes the sample variance."""

    input: str
    """The input column from which the sample variance is computed."""

    def as_dict(self) -> dict:
        """Serializes the VarSampFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the VarSampFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.input is not None:
            body["input"] = self.input
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> VarSampFunction:
        """Deserializes the VarSampFunction from a dictionary."""
        return cls(input=d.get("input", None))


class ViewType(Enum):
    """Qualifier for the view type."""

    ACTIVE_ONLY = "ACTIVE_ONLY"
    ALL = "ALL"
    DELETED_ONLY = "DELETED_ONLY"


class ExperimentsAPI:
    """Experiments are the primary unit of organization in MLflow; all MLflow runs belong to an experiment. Each
    experiment lets you visualize, search, and compare runs, as well as download run artifacts or metadata for
    analysis in other tools. Experiments are maintained in a Databricks hosted MLflow tracking server.

    Experiments are located in the workspace file tree. You manage experiments using the same tools you use to
    manage other workspace objects such as folders, notebooks, and libraries."""

    def __init__(self, api_client):
        self._api = api_client

    def cancel_issue_detection_run(self, name: str) -> CancelIssueDetectionRunResponse:
        """Cancels an issue detection run that is running, whoever started it, and returns the run. The caller
        needs CAN_EDIT on the experiment. The run stops once its agent's session ends, which can take a
        moment; Issues it filed before then are kept. Cancelling a run that has already ended returns it
        unchanged.

        :param name: str
          The run to cancel, as ``experiments/{experiment}/issue-detection-runs/{job_run_id}``, where
          ``{experiment}`` is the experiment ID and ``{job_run_id}`` is the run's Jobs run ID. For example,
          ``experiments/1234567890/issue-detection-runs/987654321``.

        :returns: :class:`CancelIssueDetectionRunResponse`
        """

        body = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/mlflow/{name}/cancel", body=body, headers=headers)
        return CancelIssueDetectionRunResponse.from_dict(res)

    def create_experiment(
        self,
        name: str,
        *,
        artifact_location: Optional[str] = None,
        tags: Optional[List[ExperimentTag]] = None,
        trace_location: Optional[ExperimentTraceLocation] = None,
    ) -> CreateExperimentResponse:
        """Creates an experiment with a name. Returns the ID of the newly created experiment. Validates that
        another experiment with the same name does not already exist and fails if another experiment with the
        same name already exists.

        Throws ``RESOURCE_ALREADY_EXISTS`` if an experiment with the given name exists. Note: In some
        contexts, this error may be remapped to ``ALREADY_EXISTS``. To be safe, clients should check for both
        error codes.

        :param name: str
          Name of the experiment, as an absolute path in the workspace. Experiments cannot be created under
          ``/Repos``.
        :param artifact_location: str (optional)
          URI of the location where the artifacts of the experiment's runs are stored, such as a Unity Catalog
          volume path of the form ``dbfs:/Volumes/<catalog>/<schema>/<volume>/<path>``. The URI must have a
          scheme other than ``file`` and must not point under the MLflow-managed prefix
          ``dbfs:/databricks/mlflow-tracking``. If omitted, artifacts are stored in MLflow-managed storage.
          See https://docs.databricks.com/aws/en/mlflow/experiments for the supported locations.
        :param tags: List[:class:`ExperimentTag`] (optional)
          Tags to set on the new experiment, as key-value pairs. A request can include at most 100 tags.
        :param trace_location: :class:`ExperimentTraceLocation` (optional)
          The location where the experiment's traces are stored. When set, the underlying storage is
          provisioned and the experiment's traces are routed to it. When unset, traces are stored in the
          default MLflow backend. This field cannot be updated after the experiment is created.

        :returns: :class:`CreateExperimentResponse`
        """

        body = {}
        if artifact_location is not None:
            body["artifact_location"] = artifact_location
        if name is not None:
            body["name"] = name
        if tags is not None:
            body["tags"] = [v.as_dict() for v in tags]
        if trace_location is not None:
            body["trace_location"] = trace_location.as_dict()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/experiments/create", body=body, headers=headers)
        return CreateExperimentResponse.from_dict(res)

    def create_issue(self, parent: str, issue: Issue, *, issue_id: Optional[str] = None) -> Issue:
        """Creates an issue in an experiment. An experiment can have at most 500 Issues, of any status; creating
        one more fails with RESOURCE_EXHAUSTED, and deleting Issues makes room.

        :param parent: str
          The experiment to create the Issue in, as ``experiments/{experiment}``, where ``{experiment}`` is
          the experiment ID. For example, ``experiments/1234567890``.
        :param issue: :class:`Issue`
          Output-only fields are ignored.
        :param issue_id: str (optional)
          Optional client-chosen ID: iss- followed by 32 lowercase hex digits. A retry with the same ID fails
          with ALREADY_EXISTS rather than making a duplicate. The server generates one if unset.

        :returns: :class:`Issue`
        """

        body = issue.as_dict()
        query = {}
        if issue_id is not None:
            query["issue_id"] = issue_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/mlflow/{parent}/issues", query=query, body=body, headers=headers)
        return Issue.from_dict(res)

    def create_logged_model(
        self,
        experiment_id: str,
        *,
        model_type: Optional[str] = None,
        name: Optional[str] = None,
        params: Optional[List[LoggedModelParameter]] = None,
        source_run_id: Optional[str] = None,
        tags: Optional[List[LoggedModelTag]] = None,
    ) -> CreateLoggedModelResponse:
        """Create a logged model.

        :param experiment_id: str
          The ID of the experiment that owns the model.
        :param model_type: str (optional)
          The type of the model, such as ``"Agent"``, ``"Classifier"``, ``"LLM"``.
        :param name: str (optional)
          The name of the model (optional). If not specified one will be generated.
        :param params: List[:class:`LoggedModelParameter`] (optional)
          Parameters attached to the model.
        :param source_run_id: str (optional)
          The ID of the run that created the model.
        :param tags: List[:class:`LoggedModelTag`] (optional)
          Tags attached to the model.

        :returns: :class:`CreateLoggedModelResponse`
        """

        body = {}
        if experiment_id is not None:
            body["experiment_id"] = experiment_id
        if model_type is not None:
            body["model_type"] = model_type
        if name is not None:
            body["name"] = name
        if params is not None:
            body["params"] = [v.as_dict() for v in params]
        if source_run_id is not None:
            body["source_run_id"] = source_run_id
        if tags is not None:
            body["tags"] = [v.as_dict() for v in tags]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/logged-models", body=body, headers=headers)
        return CreateLoggedModelResponse.from_dict(res)

    def create_run(
        self,
        *,
        experiment_id: Optional[str] = None,
        run_name: Optional[str] = None,
        start_time: Optional[int] = None,
        tags: Optional[List[RunTag]] = None,
        user_id: Optional[str] = None,
    ) -> CreateRunResponse:
        """Creates a new run within an experiment. A run is usually a single execution of a machine learning or
        data ETL pipeline. MLflow uses runs to track the params, metrics, and tags associated with a single
        execution.

        :param experiment_id: str (optional)
          ID of the associated experiment.
        :param run_name: str (optional)
          The name of the run.
        :param start_time: int (optional)
          Unix timestamp in milliseconds of when the run started.
        :param tags: List[:class:`RunTag`] (optional)
          Additional metadata for run.
        :param user_id: str (optional)
          ID of the user executing the run. This field is deprecated as of MLflow 1.0, and will be removed in
          a future MLflow release. Use 'mlflow.user' tag instead.

        :returns: :class:`CreateRunResponse`
        """

        body = {}
        if experiment_id is not None:
            body["experiment_id"] = experiment_id
        if run_name is not None:
            body["run_name"] = run_name
        if start_time is not None:
            body["start_time"] = start_time
        if tags is not None:
            body["tags"] = [v.as_dict() for v in tags]
        if user_id is not None:
            body["user_id"] = user_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/runs/create", body=body, headers=headers)
        return CreateRunResponse.from_dict(res)

    def delete_experiment(self, experiment_id: str):
        """Marks an experiment and associated metadata, runs, metrics, params, and tags for deletion. If the
        experiment uses FileStore, artifacts associated with the experiment are also deleted. Only workspace
        experiments can be deleted through this method.

        :param experiment_id: str
          ID of the associated experiment.


        """

        body = {}
        if experiment_id is not None:
            body["experiment_id"] = experiment_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/experiments/delete", body=body, headers=headers)

    def delete_issue(self, name: str, *, force: Optional[bool] = None, sql_warehouse_id: Optional[str] = None):
        """Deletes an issue. Fails if assessments on the experiment's Unity Catalog traces reference it, unless
        ``force`` is set to delete them too. An assessment written shortly before the request might not be
        found yet, so it is neither checked nor deleted.

        :param name: str
          The Issue to delete, as ``experiments/{experiment}/issues/{issue}``, where ``{experiment}`` is the
          experiment ID and ``{issue}`` is the Issue ID: ``iss-`` followed by 32 lowercase hex digits. For
          example, ``experiments/1234567890/issues/iss-0123456789abcdef0123456789abcdef``.
        :param force: bool (optional)
          Whether to also delete the assessments that reference the Issue on the experiment's Unity Catalog
          traces. Defaults to false.
        :param sql_warehouse_id: str (optional)
          The SQL warehouse that searches and deletes the Issue's assessments. Required when the experiment's
          traces are stored in Unity Catalog.


        """

        query = {}
        if force is not None:
            query["force"] = force
        if sql_warehouse_id is not None:
            query["sql_warehouse_id"] = sql_warehouse_id
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/mlflow/{name}", query=query, headers=headers)

    def delete_logged_model(self, model_id: str):
        """Delete a logged model.

        :param model_id: str
          The ID of the logged model to delete.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/mlflow/logged-models/{model_id}", headers=headers)

    def delete_logged_model_tag(self, model_id: str, tag_key: str):
        """Delete a tag on a logged model.

        :param model_id: str
          The ID of the logged model to delete the tag from.
        :param tag_key: str
          The tag key.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/mlflow/logged-models/{model_id}/tags/{tag_key}", headers=headers)

    def delete_run(self, run_id: str):
        """Marks a run for deletion.

        :param run_id: str
          ID of the run to delete.


        """

        body = {}
        if run_id is not None:
            body["run_id"] = run_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/runs/delete", body=body, headers=headers)

    def delete_runs(
        self, experiment_id: str, max_timestamp_millis: int, *, max_runs: Optional[int] = None
    ) -> DeleteRunsResponse:
        """Bulk delete runs in an experiment that were created prior to or at the specified timestamp. Deletes at
        most max_runs per request. See the cloud-specific MLflow runs documentation for a Python client
        example.

        :param experiment_id: str
          The ID of the experiment containing the runs to delete.
        :param max_timestamp_millis: int
          The maximum creation timestamp in milliseconds since the UNIX epoch for deleting runs. Only runs
          created prior to or at this timestamp are deleted.
        :param max_runs: int (optional)
          An optional positive integer indicating the maximum number of runs to delete. The maximum allowed
          value for max_runs is 10000.

        :returns: :class:`DeleteRunsResponse`
        """

        body = {}
        if experiment_id is not None:
            body["experiment_id"] = experiment_id
        if max_runs is not None:
            body["max_runs"] = max_runs
        if max_timestamp_millis is not None:
            body["max_timestamp_millis"] = max_timestamp_millis
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/databricks/runs/delete-runs", body=body, headers=headers)
        return DeleteRunsResponse.from_dict(res)

    def delete_tag(self, run_id: str, key: str):
        """Deletes a tag on a run. Tags are run metadata that can be updated during a run and after a run
        completes.

        :param run_id: str
          ID of the run that the tag was logged under. Must be provided.
        :param key: str
          Name of the tag. Maximum size is 255 bytes. Must be provided.


        """

        body = {}
        if key is not None:
            body["key"] = key
        if run_id is not None:
            body["run_id"] = run_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/runs/delete-tag", body=body, headers=headers)

    def detect_issues(
        self,
        parent: str,
        *,
        filter_string: Optional[str] = None,
        idempotency_token: Optional[str] = None,
        sql_warehouse_id: Optional[str] = None,
        trace_ids: Optional[List[str]] = None,
    ) -> DetectIssuesResponse:
        """Starts an issue detection run over the experiment's traces, and returns the run as soon as it starts,
        before its analysis finishes. A Genie Code agent analyzes the traces as the caller, which might take a
        long time. The run is a Jobs run, and files its findings as Issues. The caller needs CAN_EDIT on the
        experiment, which must store its traces in Unity Catalog; otherwise this fails with BAD_REQUEST. The
        caller also needs SELECT on the trace tables and MODIFY on the table that stores the traces'
        assessments, plus USE CATALOG and USE SCHEMA on their catalogs and schemas; otherwise this fails with
        PERMISSION_DENIED before any run starts. An experiment can have several runs at once. Retrying a
        request with the same ``idempotency_token`` returns the run the first request started.

        :param parent: str
          The experiment whose traces the run analyzes, as ``experiments/{experiment}``, where
          ``{experiment}`` is the experiment ID. For example, ``experiments/1234567890``.
        :param filter_string: str (optional)
          Restricts the run to traces that match this filter, written in MLflow's trace search syntax:
          conditions joined with AND, on fields such as trace.status, trace.name, trace.timestamp_ms,
          trace.execution_time_ms, tags.<key> and metadata.<key>. For example: ``trace.timestamp_ms >
          1711089570679 AND tags.env = 'prod'``. DetectIssues doesn't parse the filter, so a filter that
          MLflow rejects fails the run. The filter can be at most 2048 UTF-8 bytes, with no control
          characters.

          The run has no default time window. When the filter has no bounds on trace.timestamp_ms, or is
          unset, the run's agent chooses which matching traces to analyze. It starts with a broad search of
          the most recent traces, and adds targeted searches, such as for traces with errors, slow traces and
          particular trace names. Each search returns at most 100 traces. That limit applies to each search
          rather than to the run, and the run doesn't promise to cover every matching trace: it analyzes the
          traces its searches return, without sampling them at random.
        :param idempotency_token: str (optional)
          A token the caller generates to make the request safe to retry. Generate a new token, such as a
          random UUID, for each run to start, and send the same token when retrying that request. A request
          with the same token as the caller's earlier request in the experiment returns the run that request
          started, instead of starting another. Requests with different tokens, or without one, each start a
          run. The token can be any string of at most 64 characters, with no control characters. For example,
          ``6b2d1c7e-4f3a-4e8b-9a1d-2c5e7f9b0a13``.
        :param sql_warehouse_id: str (optional)
          The SQL warehouse the run reads the experiment's traces through. If set, every trace read uses this
          warehouse; when unset, the run uses the compute the experiment's traces page would choose for the
          caller.
        :param trace_ids: List[str] (optional)
          Restricts the run to exactly these traces, such as the traces a user selected. When set, the run's
          agent reads only these traces, and the request can't also set ``filter_string``. Each ID is a Unity
          Catalog trace ID: 32 lowercase hex digits, with no ``tr-`` prefix. The list can hold at most 100
          distinct IDs. For example, ``5b8aedc3e2a4f1b09c7d6e5f4a3b2c1d``.

        :returns: :class:`DetectIssuesResponse`
        """

        body = {}
        if filter_string is not None:
            body["filter_string"] = filter_string
        if idempotency_token is not None:
            body["idempotency_token"] = idempotency_token
        if sql_warehouse_id is not None:
            body["sql_warehouse_id"] = sql_warehouse_id
        if trace_ids is not None:
            body["trace_ids"] = [v for v in trace_ids]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/mlflow/{parent}/issues:detect", body=body, headers=headers)
        return DetectIssuesResponse.from_dict(res)

    def finalize_logged_model(self, model_id: str, status: LoggedModelStatus) -> FinalizeLoggedModelResponse:
        """Finalize a logged model.

        :param model_id: str
          The ID of the logged model to finalize.
        :param status: :class:`LoggedModelStatus`
          Whether or not the model is ready for use. ``"LOGGED_MODEL_UPLOAD_FAILED"`` indicates that something
          went wrong when logging the model weights / agent code.

        :returns: :class:`FinalizeLoggedModelResponse`
        """

        body = {}
        if status is not None:
            body["status"] = status.value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.0/mlflow/logged-models/{model_id}", body=body, headers=headers)
        return FinalizeLoggedModelResponse.from_dict(res)

    def get_by_name(self, experiment_name: str) -> GetExperimentByNameResponse:
        """Gets metadata for an experiment.

        This endpoint will return deleted experiments, but prefers the active experiment if an active and
        deleted experiment share the same name. If multiple deleted experiments share the same name, the API
        will return one of them.

        Throws ``RESOURCE_DOES_NOT_EXIST`` if no experiment with the specified name exists.

        :param experiment_name: str
          Name of the associated experiment.

        :returns: :class:`GetExperimentByNameResponse`
        """

        query = {}
        if experiment_name is not None:
            query["experiment_name"] = experiment_name
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", "/api/2.0/mlflow/experiments/get-by-name", query=query, headers=headers)
        return GetExperimentByNameResponse.from_dict(res)

    def get_experiment(self, experiment_id: str) -> GetExperimentResponse:
        """Gets metadata for an experiment. This method works on deleted experiments.

        :param experiment_id: str
          ID of the associated experiment.

        :returns: :class:`GetExperimentResponse`
        """

        query = {}
        if experiment_id is not None:
            query["experiment_id"] = experiment_id
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", "/api/2.0/mlflow/experiments/get", query=query, headers=headers)
        return GetExperimentResponse.from_dict(res)

    def get_history(
        self,
        metric_key: str,
        *,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
        run_id: Optional[str] = None,
        run_uuid: Optional[str] = None,
    ) -> Iterator[Metric]:
        """Gets a list of all values for the specified metric for a given run.

        :param metric_key: str
          Name of the metric.
        :param max_results: int (optional)
          Maximum number of Metric records to return per paginated request. Default is set to 25,000. If set
          higher than 25,000, a request Exception will be raised.
        :param page_token: str (optional)
          Token indicating the page of metric histories to fetch.
        :param run_id: str (optional)
          ID of the run from which to fetch metric values. Must be provided.
        :param run_uuid: str (optional)
          [Deprecated, use ``run_id`` instead] ID of the run from which to fetch metric values. This field
          will be removed in a future MLflow version.

        :returns: Iterator over :class:`Metric`
        """

        query = {}
        if max_results is not None:
            query["max_results"] = max_results
        if metric_key is not None:
            query["metric_key"] = metric_key
        if page_token is not None:
            query["page_token"] = page_token
        if run_id is not None:
            query["run_id"] = run_id
        if run_uuid is not None:
            query["run_uuid"] = run_uuid
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.0/mlflow/metrics/get-history", query=query, headers=headers)
            if "metrics" in json:
                for v in json["metrics"]:
                    yield Metric.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def get_issue(self, name: str) -> Issue:
        """Gets an issue.

        :param name: str
          The Issue to get, as ``experiments/{experiment}/issues/{issue}``, where ``{experiment}`` is the
          experiment ID and ``{issue}`` is the Issue ID: ``iss-`` followed by 32 lowercase hex digits. For
          example, ``experiments/1234567890/issues/iss-0123456789abcdef0123456789abcdef``.

        :returns: :class:`Issue`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/mlflow/{name}", headers=headers)
        return Issue.from_dict(res)

    def get_issue_detection_run(self, name: str) -> IssueDetectionRun:
        """Gets an issue detection run, which anyone who can read the experiment can see, whoever started it.

        :param name: str
          The run to get, as ``experiments/{experiment}/issue-detection-runs/{job_run_id}``, where
          ``{experiment}`` is the experiment ID and ``{job_run_id}`` is the run's Jobs run ID. For example,
          ``experiments/1234567890/issue-detection-runs/987654321``.

        :returns: :class:`IssueDetectionRun`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/mlflow/{name}", headers=headers)
        return IssueDetectionRun.from_dict(res)

    def get_logged_model(self, model_id: str) -> GetLoggedModelResponse:
        """Get a logged model.

        :param model_id: str
          The ID of the logged model to retrieve.

        :returns: :class:`GetLoggedModelResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/mlflow/logged-models/{model_id}", headers=headers)
        return GetLoggedModelResponse.from_dict(res)

    def get_permission_levels(self, experiment_id: str) -> GetExperimentPermissionLevelsResponse:
        """Gets the permission levels that a user can have on an object.

        :param experiment_id: str
          The experiment for which to get or manage permissions.

        :returns: :class:`GetExperimentPermissionLevelsResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/permissions/experiments/{experiment_id}/permissionLevels", headers=headers)
        return GetExperimentPermissionLevelsResponse.from_dict(res)

    def get_permissions(self, experiment_id: str) -> ExperimentPermissions:
        """Gets the permissions of an experiment. Experiments can inherit permissions from their root object.

        :param experiment_id: str
          The experiment for which to get or manage permissions.

        :returns: :class:`ExperimentPermissions`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/permissions/experiments/{experiment_id}", headers=headers)
        return ExperimentPermissions.from_dict(res)

    def get_run(self, run_id: str, *, run_uuid: Optional[str] = None) -> GetRunResponse:
        """Gets the metadata, metrics, params, and tags for a run. In the case where multiple metrics with the
        same key are logged for a run, return only the value with the latest timestamp.

        If there are multiple values with the latest timestamp, return the maximum of these values.

        :param run_id: str
          ID of the run to fetch. Must be provided.
        :param run_uuid: str (optional)
          [Deprecated, use ``run_id`` instead] ID of the run to fetch. This field will be removed in a future
          MLflow version.

        :returns: :class:`GetRunResponse`
        """

        query = {}
        if run_id is not None:
            query["run_id"] = run_id
        if run_uuid is not None:
            query["run_uuid"] = run_uuid
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", "/api/2.0/mlflow/runs/get", query=query, headers=headers)
        return GetRunResponse.from_dict(res)

    def list_artifacts(
        self,
        *,
        page_token: Optional[str] = None,
        path: Optional[str] = None,
        run_id: Optional[str] = None,
        run_uuid: Optional[str] = None,
    ) -> Iterator[FileInfo]:
        """List artifacts for a run. Takes an optional ``artifact_path`` prefix which if specified, the response
        contains only artifacts with the specified prefix. A maximum of 1000 artifacts will be retrieved for
        UC Volumes. Please call ``/api/2.0/fs/directories{directory_path}`` for listing artifacts in UC
        Volumes, which supports pagination. See [List directory contents | Files
        API](/api/workspace/files/listdirectorycontents).

        :param page_token: str (optional)
          The token indicating the page of artifact results to fetch. ``page_token`` is not supported when
          listing artifacts in UC Volumes. A maximum of 1000 artifacts will be retrieved for UC Volumes.
          Please call ``/api/2.0/fs/directories{directory_path}`` for listing artifacts in UC Volumes, which
          supports pagination. See [List directory contents | Files
          API](/api/workspace/files/listdirectorycontents).
        :param path: str (optional)
          Filter artifacts matching this path (a relative path from the root artifact directory).
        :param run_id: str (optional)
          ID of the run whose artifacts to list. Must be provided.
        :param run_uuid: str (optional)
          [Deprecated, use ``run_id`` instead] ID of the run whose artifacts to list. This field will be
          removed in a future MLflow version.

        :returns: Iterator over :class:`FileInfo`
        """

        query = {}
        if page_token is not None:
            query["page_token"] = page_token
        if path is not None:
            query["path"] = path
        if run_id is not None:
            query["run_id"] = run_id
        if run_uuid is not None:
            query["run_uuid"] = run_uuid
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.0/mlflow/artifacts/list", query=query, headers=headers)
            if "files" in json:
                for v in json["files"]:
                    yield FileInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_experiments(
        self,
        *,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
        view_type: Optional[ViewType] = None,
    ) -> Iterator[Experiment]:
        """Gets a list of all experiments, ordered by creation time with the newest first.

        :param max_results: int (optional)
          Maximum number of experiments desired. If ``max_results`` is unspecified, return all experiments. If
          ``max_results`` is too large, it'll be automatically capped at 1000. Callers of this endpoint are
          encouraged to pass max_results explicitly and leverage page_token to iterate through experiments.
        :param page_token: str (optional)
          Page token returned as ``next_page_token`` by a previous call. Omit it to fetch the first page.
        :param view_type: :class:`ViewType` (optional)
          Qualifier for type of experiments to be returned. If unspecified, return only active experiments.

        :returns: Iterator over :class:`Experiment`
        """

        query = {}
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        if view_type is not None:
            query["view_type"] = view_type.value
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.0/mlflow/experiments/list", query=query, headers=headers)
            if "experiments" in json:
                for v in json["experiments"]:
                    yield Experiment.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def log_batch(
        self,
        *,
        metrics: Optional[List[Metric]] = None,
        params: Optional[List[Param]] = None,
        run_id: Optional[str] = None,
        tags: Optional[List[RunTag]] = None,
    ):
        """Logs a batch of metrics, params, and tags for a run. If any data failed to be persisted, the server
        will respond with an error (non-200 status code).

        In case of error (due to internal server error or an invalid request), partial data may be written.

        You can write metrics, params, and tags in interleaving fashion, but within a given entity type are
        guaranteed to follow the order specified in the request body.

        The overwrite behavior for metrics, params, and tags is as follows:

        - Metrics: metric values are never overwritten. Logging a metric (key, value, timestamp) appends to
          the set of values for the metric with the provided key.
        - Tags: tag values can be overwritten by successive writes to the same tag key. That is, if multiple
          tag values with the same key are provided in the same API request, the last-provided tag value is
          written. Logging the same tag (key, value) is permitted. Specifically, logging a tag is idempotent.
        - Parameters: once written, param values cannot be changed (attempting to overwrite a param value will
          result in an error). However, logging the same param (key, value) is permitted. Specifically,
          logging a param is idempotent.

        Request Limits

        A single JSON-serialized API request may be up to 1 MB in size and contain:

        - No more than 1000 metrics, params, and tags in total
        - Up to 1000 metrics
        - Up to 100 params
        - Up to 100 tags

        For example, a valid request might contain 900 metrics, 50 params, and 50 tags, but logging 900
        metrics, 50 params, and 51 tags is invalid.

        The following limits also apply to metric, param, and tag keys and values:

        - Metric keys, param keys, and tag keys can be up to 250 characters in length
        - Parameter and tag values can be up to 250 characters in length

        :param metrics: List[:class:`Metric`] (optional)
          Metrics to log. A single request can contain up to 1000 metrics, and up to 1000 metrics, params, and
          tags in total.
        :param params: List[:class:`Param`] (optional)
          Params to log. A single request can contain up to 100 params, and up to 1000 metrics, params, and
          tags in total.
        :param run_id: str (optional)
          ID of the run to log under
        :param tags: List[:class:`RunTag`] (optional)
          Tags to log. A single request can contain up to 100 tags, and up to 1000 metrics, params, and tags
          in total.


        """

        body = {}
        if metrics is not None:
            body["metrics"] = [v.as_dict() for v in metrics]
        if params is not None:
            body["params"] = [v.as_dict() for v in params]
        if run_id is not None:
            body["run_id"] = run_id
        if tags is not None:
            body["tags"] = [v.as_dict() for v in tags]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/runs/log-batch", body=body, headers=headers)

    def log_inputs(
        self, run_id: str, *, datasets: Optional[List[DatasetInput]] = None, models: Optional[List[ModelInput]] = None
    ):
        """Logs inputs, such as datasets and models, to an MLflow Run.

        :param run_id: str
          ID of the run to log under
        :param datasets: List[:class:`DatasetInput`] (optional)
          Dataset inputs
        :param models: List[:class:`ModelInput`] (optional)
          Model inputs


        """

        body = {}
        if datasets is not None:
            body["datasets"] = [v.as_dict() for v in datasets]
        if models is not None:
            body["models"] = [v.as_dict() for v in models]
        if run_id is not None:
            body["run_id"] = run_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/runs/log-inputs", body=body, headers=headers)

    def log_logged_model_params(self, model_id: str, *, params: Optional[List[LoggedModelParameter]] = None):
        """Logs params for a logged model. A param is a key-value pair (string key, string value). Examples
        include hyperparameters used for ML model training. A param can be logged only once for a logged
        model, and attempting to overwrite an existing param with a different value will result in an error.

        :param model_id: str
          The ID of the logged model to log params for.
        :param params: List[:class:`LoggedModelParameter`] (optional)
          Parameters to attach to the model.


        """

        body = {}
        if params is not None:
            body["params"] = [v.as_dict() for v in params]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", f"/api/2.0/mlflow/logged-models/{model_id}/params", body=body, headers=headers)

    def log_metric(
        self,
        key: str,
        value: float,
        timestamp: int,
        *,
        dataset_digest: Optional[str] = None,
        dataset_name: Optional[str] = None,
        model_id: Optional[str] = None,
        run_id: Optional[str] = None,
        run_uuid: Optional[str] = None,
        step: Optional[int] = None,
    ):
        """Log a metric for a run. A metric is a key-value pair (string key, float value) with an associated
        timestamp. Examples include the various metrics that represent ML model accuracy. A metric can be
        logged multiple times.

        :param key: str
          Name of the metric.
        :param value: float
          Double value of the metric being logged.
        :param timestamp: int
          Unix timestamp in milliseconds at the time metric was logged.
        :param dataset_digest: str (optional)
          Dataset digest of the dataset associated with the metric, e.g. an md5 hash of the dataset that
          uniquely identifies it within datasets of the same name.
        :param dataset_name: str (optional)
          The name of the dataset associated with the metric. E.g. “my.uc.table@2” “nyc-taxi-dataset”,
          “fantastic-elk-3”
        :param model_id: str (optional)
          ID of the logged model associated with the metric, if applicable
        :param run_id: str (optional)
          ID of the run under which to log the metric. Must be provided.
        :param run_uuid: str (optional)
          [Deprecated, use ``run_id`` instead] ID of the run under which to log the metric. This field will be
          removed in a future MLflow version.
        :param step: int (optional)
          Step at which to log the metric


        """

        body = {}
        if dataset_digest is not None:
            body["dataset_digest"] = dataset_digest
        if dataset_name is not None:
            body["dataset_name"] = dataset_name
        if key is not None:
            body["key"] = key
        if model_id is not None:
            body["model_id"] = model_id
        if run_id is not None:
            body["run_id"] = run_id
        if run_uuid is not None:
            body["run_uuid"] = run_uuid
        if step is not None:
            body["step"] = step
        if timestamp is not None:
            body["timestamp"] = timestamp
        if value is not None:
            body["value"] = value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/runs/log-metric", body=body, headers=headers)

    def log_model(self, *, model_json: Optional[str] = None, run_id: Optional[str] = None):
        """**Note:** the [Create a logged model](/api/workspace/experiments/createloggedmodel) API replaces this
        endpoint.

        Log a model to an MLflow Run.

        :param model_json: str (optional)
          MLmodel file in json format.
        :param run_id: str (optional)
          ID of the run to log under


        """

        body = {}
        if model_json is not None:
            body["model_json"] = model_json
        if run_id is not None:
            body["run_id"] = run_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/runs/log-model", body=body, headers=headers)

    def log_outputs(self, run_id: str, *, models: Optional[List[ModelOutput]] = None):
        """Logs outputs, such as models, from an MLflow Run.

        :param run_id: str
          The ID of the Run from which to log outputs.
        :param models: List[:class:`ModelOutput`] (optional)
          The model outputs from the Run.


        """

        body = {}
        if models is not None:
            body["models"] = [v.as_dict() for v in models]
        if run_id is not None:
            body["run_id"] = run_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/runs/outputs", body=body, headers=headers)

    def log_param(self, key: str, value: str, *, run_id: Optional[str] = None, run_uuid: Optional[str] = None):
        """Logs a param used for a run. A param is a key-value pair (string key, string value). Examples include
        hyperparameters used for ML model training and constant dates and values used in an ETL pipeline. A
        param can be logged only once for a run.

        :param key: str
          Name of the param. Maximum size is 255 bytes.
        :param value: str
          String value of the param being logged. Maximum size is 500 bytes.
        :param run_id: str (optional)
          ID of the run under which to log the param. Must be provided.
        :param run_uuid: str (optional)
          [Deprecated, use ``run_id`` instead] ID of the run under which to log the param. This field will be
          removed in a future MLflow version.


        """

        body = {}
        if key is not None:
            body["key"] = key
        if run_id is not None:
            body["run_id"] = run_id
        if run_uuid is not None:
            body["run_uuid"] = run_uuid
        if value is not None:
            body["value"] = value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/runs/log-parameter", body=body, headers=headers)

    def restore_experiment(self, experiment_id: str):
        """Restore an experiment marked for deletion. This also restores associated metadata, runs, metrics,
        params, and tags. If experiment uses FileStore, underlying artifacts associated with experiment are
        also restored.

        Only workspace experiments can be restored through this method.

        Throws ``RESOURCE_DOES_NOT_EXIST`` if experiment was never created or was permanently deleted.

        :param experiment_id: str
          ID of the associated experiment.


        """

        body = {}
        if experiment_id is not None:
            body["experiment_id"] = experiment_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/experiments/restore", body=body, headers=headers)

    def restore_run(self, run_id: str):
        """Restores a deleted run. This also restores associated metadata, runs, metrics, params, and tags.

        Throws ``RESOURCE_DOES_NOT_EXIST`` if the run was never created or was permanently deleted.

        :param run_id: str
          ID of the run to restore.


        """

        body = {}
        if run_id is not None:
            body["run_id"] = run_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/runs/restore", body=body, headers=headers)

    def restore_runs(
        self, experiment_id: str, min_timestamp_millis: int, *, max_runs: Optional[int] = None
    ) -> RestoreRunsResponse:
        """Bulk restore runs in an experiment that were deleted no earlier than the specified timestamp. Restores
        at most max_runs per request. See the cloud-specific MLflow runs documentation for a Python client
        example.

        :param experiment_id: str
          The ID of the experiment containing the runs to restore.
        :param min_timestamp_millis: int
          The minimum deletion timestamp in milliseconds since the UNIX epoch for restoring runs. Only runs
          deleted no earlier than this timestamp are restored.
        :param max_runs: int (optional)
          An optional positive integer indicating the maximum number of runs to restore. The maximum allowed
          value for max_runs is 10000.

        :returns: :class:`RestoreRunsResponse`
        """

        body = {}
        if experiment_id is not None:
            body["experiment_id"] = experiment_id
        if max_runs is not None:
            body["max_runs"] = max_runs
        if min_timestamp_millis is not None:
            body["min_timestamp_millis"] = min_timestamp_millis
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/databricks/runs/restore-runs", body=body, headers=headers)
        return RestoreRunsResponse.from_dict(res)

    def search_experiments(
        self,
        *,
        filter: Optional[str] = None,
        max_results: Optional[int] = None,
        order_by: Optional[List[str]] = None,
        page_token: Optional[str] = None,
        view_type: Optional[ViewType] = None,
    ) -> Iterator[Experiment]:
        """Searches for experiments that satisfy specified search criteria.

        :param filter: str (optional)
          Filter condition on the experiment name and tags. The ``name`` attribute and ``tags.<key>`` support
          the operators ``=``, ``!=``, ``LIKE`` and ``ILIKE`` (case-insensitive ``LIKE``), string values are
          wrapped in single quotes, and several conditions can be combined with ``AND``. No wildcard is added
          automatically, so include ``%`` in a ``LIKE`` pattern where you need one.
        :param max_results: int (optional)
          Maximum number of experiments to return per page. Larger values are capped by the server, so use
          ``page_token`` to retrieve further pages.
        :param order_by: List[str] (optional)
          Columns to order the results by, each given as ``name``, ``basename`` (the last segment of the
          name), ``experiment_id``, ``creation_time`` or ``last_update_time`` with an optional ``ASC`` or
          ``DESC`` suffix, where ``ASC`` is the default. If omitted, results are ordered by last update time
          with the most recently updated experiment first. Tiebreaks are done by experiment id DESC.
        :param page_token: str (optional)
          Page token returned as ``next_page_token`` by a previous call. Omit it to fetch the first page.
        :param view_type: :class:`ViewType` (optional)
          Qualifier for type of experiments to be returned. If unspecified, return only active experiments.

        :returns: Iterator over :class:`Experiment`
        """

        body = {}
        if filter is not None:
            body["filter"] = filter
        if max_results is not None:
            body["max_results"] = max_results
        if order_by is not None:
            body["order_by"] = [v for v in order_by]
        if page_token is not None:
            body["page_token"] = page_token
        if view_type is not None:
            body["view_type"] = view_type.value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("POST", "/api/2.0/mlflow/experiments/search", body=body, headers=headers)
            if "experiments" in json:
                for v in json["experiments"]:
                    yield Experiment.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            body["page_token"] = json["next_page_token"]

    def search_issues(
        self,
        parent: str,
        *,
        categories: Optional[List[str]] = None,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
        query: Optional[str] = None,
        severities: Optional[List[IssueSeverity]] = None,
        sort_key: Optional[IssueSortKey] = None,
        sort_order: Optional[SortOrder] = None,
        statuses: Optional[List[IssueStatus]] = None,
        tag_filters: Optional[List[IssueTagFilter]] = None,
        view: Optional[IssueView] = None,
    ) -> Iterator[Issue]:
        """Searches the issues in an experiment, filtered and sorted.

        :param parent: str
          The experiment to search, as ``experiments/{experiment}``, where ``{experiment}`` is the experiment
          ID. For example, ``experiments/1234567890``.
        :param categories: List[str] (optional)
          Matches Issues with any of these categories, case-insensitively.
        :param page_size: int (optional)
          Defaults to 20; values above 100 are clamped.
        :param page_token: str (optional)
          Expires after 15 minutes. Every other argument except ``view`` must match the request that returned
          the token.
        :param query: str (optional)
          Case-insensitive substring match on title.
        :param severities: List[:class:`IssueSeverity`] (optional)
          Matches Issues with any of these severities.
        :param sort_key: :class:`IssueSortKey` (optional)
          Defaults to SEVERITY.
        :param sort_order: :class:`SortOrder` (optional)
          Defaults to DESCENDING.
        :param statuses: List[:class:`IssueStatus`] (optional)
          Matches Issues with any of these statuses. Different filters AND together, and an empty filter
          matches every Issue.
        :param tag_filters: List[:class:`IssueTagFilter`] (optional)
          Matches Issues that satisfy every filter. At most 10 filters of 20 values each.
        :param view: :class:`IssueView` (optional)
          Defaults to BASIC.

        :returns: Iterator over :class:`Issue`
        """

        body = {}
        if categories is not None:
            body["categories"] = [v for v in categories]
        if page_size is not None:
            body["page_size"] = page_size
        if page_token is not None:
            body["page_token"] = page_token
        if query is not None:
            body["query"] = query
        if severities is not None:
            body["severities"] = [v.value for v in severities]
        if sort_key is not None:
            body["sort_key"] = sort_key.value
        if sort_order is not None:
            body["sort_order"] = sort_order.value
        if statuses is not None:
            body["statuses"] = [v.value for v in statuses]
        if tag_filters is not None:
            body["tag_filters"] = [v.as_dict() for v in tag_filters]
        if view is not None:
            body["view"] = view.value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("POST", f"/api/2.0/mlflow/{parent}/issues:search", body=body, headers=headers)
            if "issues" in json:
                for v in json["issues"]:
                    yield Issue.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            body["page_token"] = json["next_page_token"]

    def search_logged_models(
        self,
        *,
        datasets: Optional[List[SearchLoggedModelsDataset]] = None,
        experiment_ids: Optional[List[str]] = None,
        filter: Optional[str] = None,
        max_results: Optional[int] = None,
        order_by: Optional[List[SearchLoggedModelsOrderBy]] = None,
        page_token: Optional[str] = None,
    ) -> SearchLoggedModelsResponse:
        """Search for Logged Models that satisfy specified search criteria.

        :param datasets: List[:class:`SearchLoggedModelsDataset`] (optional)
          List of datasets on which to apply the metrics filter clauses. For example, a filter with
          ``metrics.accuracy > 0.9`` and dataset info with name "test_dataset" means we will return all logged
          models with accuracy > 0.9 on the test_dataset. Metric values from ANY dataset matching the criteria
          are considered. If no datasets are specified, then metrics across all datasets are considered in the
          filter.
        :param experiment_ids: List[str] (optional)
          The IDs of the experiments in which to search for logged models.
        :param filter: str (optional)
          A filter expression over logged model info and data that allows returning a subset of logged models.
          The syntax is a subset of SQL that supports AND'ing together binary operations.

          Example: ``params.alpha < 0.3 AND metrics.accuracy > 0.9``.
        :param max_results: int (optional)
          The maximum number of Logged Models to return. The maximum limit is 50.
        :param order_by: List[:class:`SearchLoggedModelsOrderBy`] (optional)
          The list of columns for ordering the results, with additional fields for sorting criteria.
        :param page_token: str (optional)
          The token indicating the page of logged models to fetch.

        :returns: :class:`SearchLoggedModelsResponse`
        """

        body = {}
        if datasets is not None:
            body["datasets"] = [v.as_dict() for v in datasets]
        if experiment_ids is not None:
            body["experiment_ids"] = [v for v in experiment_ids]
        if filter is not None:
            body["filter"] = filter
        if max_results is not None:
            body["max_results"] = max_results
        if order_by is not None:
            body["order_by"] = [v.as_dict() for v in order_by]
        if page_token is not None:
            body["page_token"] = page_token
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/logged-models/search", body=body, headers=headers)
        return SearchLoggedModelsResponse.from_dict(res)

    def search_runs(
        self,
        *,
        experiment_ids: Optional[List[str]] = None,
        filter: Optional[str] = None,
        max_results: Optional[int] = None,
        order_by: Optional[List[str]] = None,
        page_token: Optional[str] = None,
        run_view_type: Optional[ViewType] = None,
    ) -> Iterator[Run]:
        """Searches for runs that satisfy expressions.

        Search expressions can use metric, param, and tag keys.

        :param experiment_ids: List[str] (optional)
          List of experiment IDs to search over.
        :param filter: str (optional)
          A filter expression over params, metrics, and tags, that allows returning a subset of runs. The
          syntax is a subset of SQL that supports ANDing together binary operations between a param, metric,
          or tag and a constant.

          Example: ``metrics.rmse < 1 and params.model_class = 'LogisticRegression'``

          You can select columns with special characters (hyphen, space, period, etc.) by using double quotes:
          ``metrics."model class" = 'LinearRegression' and tags."user-name" = 'Tomas'``

          Supported operators are ``=``, ``!=``, ``>``, ``>=``, ``<``, and ``<=``.
        :param max_results: int (optional)
          Maximum number of runs desired. Max threshold is 50000
        :param order_by: List[str] (optional)
          List of columns to be ordered by, including attributes, params, metrics, and tags with an optional
          ``"DESC"`` or ``"ASC"`` annotation, where ``"ASC"`` is the default. Example: ``["params.input DESC",
          "metrics.alpha ASC", "metrics.rmse"]``. Tiebreaks are done by start_time ``DESC`` followed by
          ``run_id`` for runs with the same start time (and this is the default ordering criterion if order_by
          is not provided).
        :param page_token: str (optional)
          Token for the current page of runs.
        :param run_view_type: :class:`ViewType` (optional)
          Whether to display only active, only deleted, or all runs. Defaults to only active runs.

        :returns: Iterator over :class:`Run`
        """

        body = {}
        if experiment_ids is not None:
            body["experiment_ids"] = [v for v in experiment_ids]
        if filter is not None:
            body["filter"] = filter
        if max_results is not None:
            body["max_results"] = max_results
        if order_by is not None:
            body["order_by"] = [v for v in order_by]
        if page_token is not None:
            body["page_token"] = page_token
        if run_view_type is not None:
            body["run_view_type"] = run_view_type.value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("POST", "/api/2.0/mlflow/runs/search", body=body, headers=headers)
            if "runs" in json:
                for v in json["runs"]:
                    yield Run.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            body["page_token"] = json["next_page_token"]

    def set_experiment_tag(self, experiment_id: str, key: str, value: str):
        """Sets a tag on an experiment. Experiment tags are metadata that can be updated.

        :param experiment_id: str
          ID of the experiment under which to log the tag. Must be provided.
        :param key: str
          Key of the tag. Keys are at most 255 characters long. Setting a key that already exists replaces its
          value. System tags such as ``mlflow.ownerId``, ``mlflow.ownerEmail`` and ``mlflow.experimentType``
          cannot be set.
        :param value: str
          Value of the tag. Values are at most 65535 characters long.


        """

        body = {}
        if experiment_id is not None:
            body["experiment_id"] = experiment_id
        if key is not None:
            body["key"] = key
        if value is not None:
            body["value"] = value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/experiments/set-experiment-tag", body=body, headers=headers)

    def set_logged_model_tags(self, model_id: str, *, tags: Optional[List[LoggedModelTag]] = None):
        """Set tags for a logged model.

        :param model_id: str
          The ID of the logged model to set the tags on.
        :param tags: List[:class:`LoggedModelTag`] (optional)
          The tags to set on the logged model.


        """

        body = {}
        if tags is not None:
            body["tags"] = [v.as_dict() for v in tags]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("PATCH", f"/api/2.0/mlflow/logged-models/{model_id}/tags", body=body, headers=headers)

    def set_permissions(
        self, experiment_id: str, *, access_control_list: Optional[List[ExperimentAccessControlRequest]] = None
    ) -> ExperimentPermissions:
        """Sets permissions on an object, replacing existing permissions if they exist. Deletes all direct
        permissions if none are specified. Objects can inherit permissions from their root object.

        :param experiment_id: str
          The experiment for which to get or manage permissions.
        :param access_control_list: List[:class:`ExperimentAccessControlRequest`] (optional)

        :returns: :class:`ExperimentPermissions`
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

        res = self._api.do("PUT", f"/api/2.0/permissions/experiments/{experiment_id}", body=body, headers=headers)
        return ExperimentPermissions.from_dict(res)

    def set_tag(self, key: str, value: str, *, run_id: Optional[str] = None, run_uuid: Optional[str] = None):
        """Sets a tag on a run. Tags are run metadata that can be updated during a run and after a run completes.

        :param key: str
          Name of the tag. Keys up to 250 bytes in size are supported.
        :param value: str
          String value of the tag being logged. Values up to 64KB in size are supported.
        :param run_id: str (optional)
          ID of the run under which to log the tag. Must be provided.
        :param run_uuid: str (optional)
          [Deprecated, use ``run_id`` instead] ID of the run under which to log the tag. This field will be
          removed in a future MLflow version.


        """

        body = {}
        if key is not None:
            body["key"] = key
        if run_id is not None:
            body["run_id"] = run_id
        if run_uuid is not None:
            body["run_uuid"] = run_uuid
        if value is not None:
            body["value"] = value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/runs/set-tag", body=body, headers=headers)

    def update_experiment(self, experiment_id: str, *, new_name: Optional[str] = None):
        """Updates experiment metadata. Only workspace experiments can be updated; a notebook experiment takes
        its name from its notebook.

        :param experiment_id: str
          ID of the associated experiment.
        :param new_name: str (optional)
          New name for the experiment, as an absolute path in the workspace. The new name must be unique.


        """

        body = {}
        if experiment_id is not None:
            body["experiment_id"] = experiment_id
        if new_name is not None:
            body["new_name"] = new_name
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/experiments/update", body=body, headers=headers)

    def update_issue(self, name: str, issue: Issue, update_mask: FieldMask) -> Issue:
        """Updates the fields of an issue named in ``update_mask``.

        :param name: str
          The Issue's resource name, as ``experiments/{experiment}/issues/{issue}``, where ``{experiment}`` is
          the experiment ID and ``{issue}`` is the Issue ID: ``iss-`` followed by 32 lowercase hex digits. For
          example, ``experiments/1234567890/issues/iss-0123456789abcdef0123456789abcdef``.
        :param issue: :class:`Issue`
          ``issue.name`` identifies the target.
        :param update_mask: FieldMask
          Accepts title, description, status, severity, categories, tags, last_seen_time, and metadata.<key>.
          A path with an empty value clears the field, except that title, status, and severity can't be
          cleared, and last_seen_time can be cleared only when source_type is MANUAL. categories and tags are
          replaced whole. metadata is updated per key: a metadata.<key> path sets that key from
          issue.metadata, or removes it when issue.metadata lacks it, and leaves the other keys alone. A bare
          metadata path is rejected.

        :returns: :class:`Issue`
        """

        body = issue.as_dict()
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

        res = self._api.do("PATCH", f"/api/2.0/mlflow/{name}", query=query, body=body, headers=headers)
        return Issue.from_dict(res)

    def update_permissions(
        self, experiment_id: str, *, access_control_list: Optional[List[ExperimentAccessControlRequest]] = None
    ) -> ExperimentPermissions:
        """Updates the permissions on an experiment. Experiments can inherit permissions from their root object.

        :param experiment_id: str
          The experiment for which to get or manage permissions.
        :param access_control_list: List[:class:`ExperimentAccessControlRequest`] (optional)

        :returns: :class:`ExperimentPermissions`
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

        res = self._api.do("PATCH", f"/api/2.0/permissions/experiments/{experiment_id}", body=body, headers=headers)
        return ExperimentPermissions.from_dict(res)

    def update_run(
        self,
        *,
        end_time: Optional[int] = None,
        run_id: Optional[str] = None,
        run_name: Optional[str] = None,
        run_uuid: Optional[str] = None,
        status: Optional[UpdateRunStatus] = None,
    ) -> UpdateRunResponse:
        """Updates run metadata.

        :param end_time: int (optional)
          Unix timestamp in milliseconds of when the run ended.
        :param run_id: str (optional)
          ID of the run to update. Must be provided.
        :param run_name: str (optional)
          Updated name of the run.
        :param run_uuid: str (optional)
          [Deprecated, use ``run_id`` instead] ID of the run to update. This field will be removed in a future
          MLflow version.
        :param status: :class:`UpdateRunStatus` (optional)
          Updated status of the run.

        :returns: :class:`UpdateRunResponse`
        """

        body = {}
        if end_time is not None:
            body["end_time"] = end_time
        if run_id is not None:
            body["run_id"] = run_id
        if run_name is not None:
            body["run_name"] = run_name
        if run_uuid is not None:
            body["run_uuid"] = run_uuid
        if status is not None:
            body["status"] = status.value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/runs/update", body=body, headers=headers)
        return UpdateRunResponse.from_dict(res)


class FeatureEngineeringAPI:
    """Feature Engineering provides APIs for managing features and materialized features."""

    def __init__(self, api_client):
        self._api = api_client

    def backfill_features(
        self,
        feature_full_names: List[str],
        backfill_ranges: List[BackfillRange],
        *,
        budget_policy_id: Optional[str] = None,
        range_mode: Optional[BackfillRangeMode] = None,
        request_id: Optional[str] = None,
        tags: Optional[Dict[str, str]] = None,
    ) -> BackfillFeaturesOperation:
        """Backfill features.

        :param feature_full_names: List[str]
          Full names of the features to backfill. All features must share the same interval between values and
          the same offset. The interval is the slide_duration of a sliding window or the window_duration of a
          tumbling window.
        :param backfill_ranges: List[:class:`BackfillRange`]
          Time ranges to backfill: ranges of source data, or of feature value times when range_mode is
          OUTPUT_RANGE. Ranges must not overlap.
        :param budget_policy_id: str (optional)
          The budget policy ID, in UUID format, used to attribute the serverless compute cost of this
          backfill. If not specified, a default budget policy may be applied.
        :param range_mode: :class:`BackfillRangeMode` (optional)
          How to read backfill_ranges. Defaults to SOURCE_RANGE.
        :param request_id: str (optional)
          Idempotency token for the request.
        :param tags: Dict[str,str] (optional)
          Custom tags to associate with this backfill. They are applied to the backfill job and forwarded to
          the underlying compute as Databricks resource tags, so backfill cost can be attributed in the
          billing system tables. These tags apply only to the backfill compute; they are not applied to the
          Unity Catalog Feature resources themselves, whose tags are managed separately through the Unity
          Catalog tagging API. A maximum of 25 tags is supported; keys and values are subject to the same
          limitations as Databricks resource tags.

        :returns: :class:`Operation`
        """

        if request_id is None or request_id == "":
            request_id = str(uuid.uuid4())
        body = {}
        if backfill_ranges is not None:
            body["backfill_ranges"] = [v.as_dict() for v in backfill_ranges]
        if budget_policy_id is not None:
            body["budget_policy_id"] = budget_policy_id
        if feature_full_names is not None:
            body["feature_full_names"] = [v for v in feature_full_names]
        if range_mode is not None:
            body["range_mode"] = range_mode.value
        if request_id is not None:
            body["request_id"] = request_id
        if tags is not None:
            body["tags"] = tags
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/feature-engineering/features:backfill", body=body, headers=headers)
        operation = Operation.from_dict(res)
        return BackfillFeaturesOperation(self, operation)

    def batch_create_materialized_features(
        self, requests: List[CreateMaterializedFeatureRequest]
    ) -> BatchCreateMaterializedFeaturesResponse:
        """Batch create materialized features.

        :param requests: List[:class:`CreateMaterializedFeatureRequest`]
          The requests to create materialized features.

        :returns: :class:`BatchCreateMaterializedFeaturesResponse`
        """

        body = {}
        if requests is not None:
            body["requests"] = [v.as_dict() for v in requests]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST", "/api/2.0/feature-engineering/materialized-features:batchCreate", body=body, headers=headers
        )
        return BatchCreateMaterializedFeaturesResponse.from_dict(res)

    def cancel_operation(self, name: str):
        """Cancel an operation.

        :param name: str
          The name of the operation resource to be cancelled.


        """

        body = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", f"/api/2.0/feature-engineering/{name}:cancel", body=body, headers=headers)

    def create_feature(self, feature: Feature) -> Feature:
        """Create a Feature.

        :param feature: :class:`Feature`
          Feature to create.

        :returns: :class:`Feature`
        """

        body = feature.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/feature-engineering/features", body=body, headers=headers)
        return Feature.from_dict(res)

    def create_feature_spec(self, feature_spec: FeatureSpec) -> FeatureSpec:
        """Create a feature spec.

        :param feature_spec: :class:`FeatureSpec`
          The feature spec to create.

        :returns: :class:`FeatureSpec`
        """

        body = feature_spec.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/feature-engineering/feature-specs", body=body, headers=headers)
        return FeatureSpec.from_dict(res)

    def create_kafka_config(self, kafka_config: KafkaConfig) -> KafkaConfig:
        """Create a Kafka config. During PrPr, Kafka configs can be read and used when creating features under
        the entire metastore. Only the creator of the Kafka config can delete it.

        :param kafka_config: :class:`KafkaConfig`

        :returns: :class:`KafkaConfig`
        """

        body = kafka_config.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/feature-engineering/features/kafka-configs", body=body, headers=headers)
        return KafkaConfig.from_dict(res)

    def create_materialization_set(
        self, materialization_set: MaterializationSet, *, request_id: Optional[str] = None
    ) -> CreateMaterializationSetOperation:
        """Create a materialization set.

        :param materialization_set: :class:`MaterializationSet`
          The materialization set to create. Set ``materialization_set_id`` to choose the identifier, or omit
          it to have one assigned.

          Members with a cron schedule or table trigger must request the same ``paused`` value. An omitted
          ``paused`` defaults to ``false``. A set can be created paused only if all members are batch
          materializations.
        :param request_id: str (optional)
          Idempotency token for the request. A second request carrying a token that has already been used
          returns the operation the first one created, whatever state it reached, and creates no second set.
          The token is not checked against the rest of the request, so reusing one for a different set returns
          the original operation rather than an error. Omit it and each request creates its own set.

        :returns: :class:`Operation`
        """

        if request_id is None or request_id == "":
            request_id = str(uuid.uuid4())
        body = materialization_set.as_dict()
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

        res = self._api.do(
            "POST", "/api/2.0/feature-engineering/materialization-sets", query=query, body=body, headers=headers
        )
        operation = Operation.from_dict(res)
        return CreateMaterializationSetOperation(self, operation)

    def create_materialized_feature(self, materialized_feature: MaterializedFeature) -> MaterializedFeature:
        """Create a materialized feature.

        :param materialized_feature: :class:`MaterializedFeature`
          The materialized feature to create.

        :returns: :class:`MaterializedFeature`
        """

        body = materialized_feature.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/feature-engineering/materialized-features", body=body, headers=headers)
        return MaterializedFeature.from_dict(res)

    def create_stream(self, stream: Stream) -> Stream:
        """Create a Stream, a governed UC entity representing an external streaming data source.

        :param stream: :class:`Stream`
          The Stream to create.

        :returns: :class:`Stream`
        """

        body = stream.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/feature-engineering/streams", body=body, headers=headers)
        return Stream.from_dict(res)

    def delete_feature(self, full_name: str):
        """Delete a Feature.

        :param full_name: str
          Name of the feature to delete.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/feature-engineering/features/{full_name}", headers=headers)

    def delete_feature_spec(self, name: str):
        """Delete a feature spec.

        :param name: str
          Three-part name (catalog.schema.feature_spec) of the feature spec to delete.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/feature-engineering/feature-specs/{name}", headers=headers)

    def delete_kafka_config(self, name: str):
        """Delete a Kafka config. During PrPr, Kafka configs can be read and used when creating features under
        the entire metastore. Only the creator of the Kafka config can delete it.

        :param name: str
          Name of the Kafka config to delete.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/feature-engineering/features/kafka-configs/{name}", headers=headers)

    def delete_materialization_set(
        self, materialization_set_id: str, *, allow_missing: Optional[bool] = None, request_id: Optional[str] = None
    ) -> DeleteMaterializationSetOperation:
        """Delete a materialization set and every materialized feature in it. The set is gone afterwards, so a
        later read returns NOT_FOUND and the set id is free to use again.

        :param materialization_set_id: str
          The ID of the materialization set to delete.
        :param allow_missing: bool (optional)
          Return success instead of NOT_FOUND when the set does not exist, so a repeated destroy is
          idempotent.
        :param request_id: str (optional)
          Idempotency token for the request. A second request carrying a token that has already been used
          returns the operation the first one created, whatever state it reached, and deletes nothing further.
          The token is not checked against the rest of the request. Omit it and each request deletes
          independently.

        :returns: :class:`Operation`
        """

        if request_id is None or request_id == "":
            request_id = str(uuid.uuid4())

        query = {}
        if allow_missing is not None:
            query["allow_missing"] = allow_missing
        if request_id is not None:
            query["request_id"] = request_id
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "DELETE",
            f"/api/2.0/feature-engineering/materialization-sets/{materialization_set_id}",
            query=query,
            headers=headers,
        )
        operation = Operation.from_dict(res)
        return DeleteMaterializationSetOperation(self, operation)

    def delete_materialized_feature(self, materialized_feature_id: str):
        """Delete a materialized feature.

        :param materialized_feature_id: str
          The ID of the materialized feature to delete.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do(
            "DELETE", f"/api/2.0/feature-engineering/materialized-features/{materialized_feature_id}", headers=headers
        )

    def delete_stream(self, name: str):
        """Delete a Stream by its full three-part name (catalog.schema.stream).

        :param name: str
          Full three-part name (catalog.schema.stream) of the Stream to delete.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/feature-engineering/streams/{name}", headers=headers)

    def get_feature(self, full_name: str) -> Feature:
        """Get a Feature.

        :param full_name: str
          Name of the feature to get.

        :returns: :class:`Feature`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/feature-engineering/features/{full_name}", headers=headers)
        return Feature.from_dict(res)

    def get_feature_spec(self, name: str) -> FeatureSpec:
        """Get a feature spec.

        :param name: str
          Three-part name (catalog.schema.feature_spec) of the feature spec to get.

        :returns: :class:`FeatureSpec`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/feature-engineering/feature-specs/{name}", headers=headers)
        return FeatureSpec.from_dict(res)

    def get_kafka_config(self, name: str) -> KafkaConfig:
        """Get a Kafka config. During PrPr, Kafka configs can be read and used when creating features under the
        entire metastore. Only the creator of the Kafka config can delete it.

        :param name: str
          Name of the Kafka config to get.

        :returns: :class:`KafkaConfig`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/feature-engineering/features/kafka-configs/{name}", headers=headers)
        return KafkaConfig.from_dict(res)

    def get_materialization_set(
        self, materialization_set_id: str, *, view: Optional[MaterializationView] = None
    ) -> MaterializationSet:
        """Get a materialization set and the materialized features in it. A set whose materialized feature
        members have all been deleted is returned with an empty member list.

        :param materialization_set_id: str
          The ID of the materialization set.
        :param view: :class:`MaterializationView` (optional)
          Which readiness details to return.

        :returns: :class:`MaterializationSet`
        """

        query = {}
        if view is not None:
            query["view"] = view.value
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/feature-engineering/materialization-sets/{materialization_set_id}",
            query=query,
            headers=headers,
        )
        return MaterializationSet.from_dict(res)

    def get_materialized_feature(
        self, materialized_feature_id: str, *, view: Optional[MaterializationView] = None
    ) -> MaterializedFeature:
        """Get a materialized feature.

        :param materialized_feature_id: str
          The ID of the materialized feature.
        :param view: :class:`MaterializationView` (optional)
          Which readiness details to return.

        :returns: :class:`MaterializedFeature`
        """

        query = {}
        if view is not None:
            query["view"] = view.value
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/feature-engineering/materialized-features/{materialized_feature_id}",
            query=query,
            headers=headers,
        )
        return MaterializedFeature.from_dict(res)

    def get_operation(self, name: str) -> Operation:
        """Get an operation.

        :param name: str
          The name of the operation resource.

        :returns: :class:`Operation`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/feature-engineering/{name}", headers=headers)
        return Operation.from_dict(res)

    def get_stream(self, name: str) -> Stream:
        """Get a Stream by its full three-part name (catalog.schema.stream).

        :param name: str
          Full three-part name (catalog.schema.stream) of the Stream to get.

        :returns: :class:`Stream`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/feature-engineering/streams/{name}", headers=headers)
        return Stream.from_dict(res)

    def list_features(
        self, catalog_name: str, schema_name: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[Feature]:
        """List Features.

        :param catalog_name: str
          Name of parent catalog for features of interest.
        :param schema_name: str
          Name of parent schema relative to its parent catalog.
        :param page_size: int (optional)
          The maximum number of results to return.
        :param page_token: str (optional)
          Pagination token to go to the next page based on a previous query.

        :returns: Iterator over :class:`Feature`
        """

        query = {}
        if catalog_name is not None:
            query["catalog_name"] = catalog_name
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        if schema_name is not None:
            query["schema_name"] = schema_name
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.0/feature-engineering/features", query=query, headers=headers)
            if "features" in json:
                for v in json["features"]:
                    yield Feature.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_kafka_configs(
        self, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[KafkaConfig]:
        """List Kafka configs. During PrPr, Kafka configs can be read and used when creating features under the
        entire metastore. Only the creator of the Kafka config can delete it.

        :param page_size: int (optional)
          The maximum number of results to return.
        :param page_token: str (optional)
          Pagination token to go to the next page based on a previous query.

        :returns: Iterator over :class:`KafkaConfig`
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
                "GET", "/api/2.0/feature-engineering/features/kafka-configs", query=query, headers=headers
            )
            if "kafka_configs" in json:
                for v in json["kafka_configs"]:
                    yield KafkaConfig.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_materialized_features(
        self, *, feature_name: Optional[str] = None, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[MaterializedFeature]:
        """List materialized features.

        :param feature_name: str (optional)
          Filter by feature name. If specified, only materialized features materialized from this feature will
          be returned.
        :param page_size: int (optional)
          The maximum number of results to return. Defaults to 100 if not specified. Cannot be greater than
          1000.
        :param page_token: str (optional)
          Pagination token to go to the next page based on a previous query.

        :returns: Iterator over :class:`MaterializedFeature`
        """

        query = {}
        if feature_name is not None:
            query["feature_name"] = feature_name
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
                "GET", "/api/2.0/feature-engineering/materialized-features", query=query, headers=headers
            )
            if "materialized_features" in json:
                for v in json["materialized_features"]:
                    yield MaterializedFeature.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_streams(
        self, *, page_size: Optional[int] = None, page_token: Optional[str] = None, parent: Optional[str] = None
    ) -> Iterator[Stream]:
        """List Streams under a given catalog.schema parent.

        :param page_size: int (optional)
          The maximum number of results to return.
        :param page_token: str (optional)
          Pagination token to go to the next page based on a previous query.
        :param parent: str (optional)
          Two-part name (catalog.schema) of the parent under which to list Streams.

        :returns: Iterator over :class:`Stream`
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
            json = self._api.do("GET", "/api/2.0/feature-engineering/streams", query=query, headers=headers)
            if "streams" in json:
                for v in json["streams"]:
                    yield Stream.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def purge_feature_entities(
        self,
        features: List[str],
        entities_table: str,
        *,
        budget_policy_id: Optional[str] = None,
        delete_rows: Optional[bool] = None,
        request_id: Optional[str] = None,
        tags: Optional[Dict[str, str]] = None,
    ) -> PurgeFeatureEntitiesOperation:
        """Purge materialized feature values for specified entities.

        :param features: List[str]
          Fully qualified names of the features to purge. At least one nonempty feature name is required. A
          request may contain at most 500 features; submit additional features in separate requests. Duplicate
          features are rejected.
        :param entities_table: str
          Fully qualified name of the Unity Catalog Delta table containing the entity keys to purge. The table
          may contain a subset of each feature's entity-key columns. A partial key match deletes all feature
          rows matching the provided key values. Non-key columns are rejected; null key values are allowed.
        :param budget_policy_id: str (optional)
          The budget policy ID, in UUID format, used to attribute the serverless compute cost of this purge.
          If not specified, a default budget policy may be applied.
        :param delete_rows: bool (optional)
          If false feature values are set to null on purge but rows are not deleted. If true then the full
          rows containing entities are deleted. Defaults to false. When true, the request must include every
          feature which shares the same ``table_name`` property in their MaterializedFeature. Features from
          multiple tables may be included if all features materialized in each table are included.
        :param request_id: str (optional)
          Optional UUID4 idempotency token for the request.
        :param tags: Dict[str,str] (optional)
          Custom tags to associate with this purge. They are applied to the purge job and forwarded to the
          underlying compute as Databricks resource tags, so purge cost can be attributed in the billing
          system tables. These tags apply only to the purge compute; they are not applied to the Unity Catalog
          Feature resources themselves, whose tags are managed separately through the Unity Catalog tagging
          API. A maximum of 25 tags is supported; keys and values are subject to the same limitations as
          Databricks resource tags.

        :returns: :class:`Operation`
        """

        if request_id is None or request_id == "":
            request_id = str(uuid.uuid4())
        body = {}
        if budget_policy_id is not None:
            body["budget_policy_id"] = budget_policy_id
        if delete_rows is not None:
            body["delete_rows"] = delete_rows
        if entities_table is not None:
            body["entities_table"] = entities_table
        if features is not None:
            body["features"] = [v for v in features]
        if request_id is not None:
            body["request_id"] = request_id
        if tags is not None:
            body["tags"] = tags
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST", "/api/2.0/feature-engineering/features:purgeFeatureEntities", body=body, headers=headers
        )
        operation = Operation.from_dict(res)
        return PurgeFeatureEntitiesOperation(self, operation)

    def trigger_materialization_set(
        self,
        materialization_set_id: str,
        *,
        materialization_time: Optional[Timestamp] = None,
        request_id: Optional[str] = None,
    ) -> TriggerMaterializationSetOperation:
        """Requests materialization of all members of the set. The set must be nonempty and contain only batch
        materializations. Runs are allowed while automatic scheduling is paused. Requested runs may wait in a
        queue, subject to queue limits and expiry.

        Returns a long-running operation that completes when every requested run reaches a terminal state.
        Success requires all runs and any required online synchronization to succeed. Individual outcomes are
        available in ``MaterializationSetTriggerProgress``.

        Use ``CancelOperation`` to request cancellation of this operation's unfinished work. Cancellation is
        best effort and does not undo completed writes. Online synchronization already in progress may
        continue.

        Runs use the features' configured windows and settling delay.

        :param materialization_set_id: str
          The ID of the materialization set to trigger.
        :param materialization_time: Timestamp (optional)
          Time used to evaluate feature values. If omitted, materialization uses the current time. Configured
          windows and delays still apply. Precision is milliseconds; sub-millisecond fractions are truncated.

          Must not be in the future. Batch jobs reject a time earlier than a target snapshot's retained
          evaluation time. That check occurs during execution: the affected run fails with
          "materialization_time ... precedes the snapshot evaluation time ...", and the failure is reported in
          the operation's run progress.

          Uses source data available at execution time. Does not guarantee recomputation of previously
          materialized values.
        :param request_id: str (optional)
          Idempotency token in UUID format. Reusing it returns the original operation without starting
          additional runs, even if the request differs or the operation has finished. If omitted, each request
          triggers independently. Supply a token to recover an uncertain submission by retrying with the same
          request_id; requests without one cannot resume it.

        :returns: :class:`Operation`
        """

        if request_id is None or request_id == "":
            request_id = str(uuid.uuid4())
        body = {}
        if materialization_time is not None:
            body["materialization_time"] = materialization_time.ToJsonString()
        if request_id is not None:
            body["request_id"] = request_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST",
            f"/api/2.0/feature-engineering/materialization-sets/{materialization_set_id}/trigger",
            body=body,
            headers=headers,
        )
        operation = Operation.from_dict(res)
        return TriggerMaterializationSetOperation(self, operation)

    def update_feature(self, full_name: str, feature: Feature, update_mask: str) -> Feature:
        """Update a Feature.

        :param full_name: str
          The full three-part name (catalog, schema, name) of the feature.
        :param feature: :class:`Feature`
          Feature whose full_name identifies the target. Only description is mutable.
        :param update_mask: str
          Fields to update. The only supported path is description.

        :returns: :class:`Feature`
        """

        body = feature.as_dict()
        query = {}
        if update_mask is not None:
            query["update_mask"] = update_mask
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH", f"/api/2.0/feature-engineering/features/{full_name}", query=query, body=body, headers=headers
        )
        return Feature.from_dict(res)

    def update_kafka_config(self, name: str, kafka_config: KafkaConfig, update_mask: FieldMask) -> KafkaConfig:
        """Update a Kafka config. During PrPr, Kafka configs can be read and used when creating features under
        the entire metastore. Only the creator of the Kafka config can delete it.

        :param name: str
          Name that uniquely identifies this Kafka config within the metastore. This will be the identifier
          used from the Feature object to reference these configs for a feature. Can be distinct from topic
          name.
        :param kafka_config: :class:`KafkaConfig`
          The Kafka config to update.
        :param update_mask: FieldMask
          The list of fields to update.

        :returns: :class:`KafkaConfig`
        """

        body = kafka_config.as_dict()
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

        res = self._api.do(
            "PATCH",
            f"/api/2.0/feature-engineering/features/kafka-configs/{name}",
            query=query,
            body=body,
            headers=headers,
        )
        return KafkaConfig.from_dict(res)

    def update_materialization_set(
        self,
        materialization_set_id: str,
        materialization_set: MaterializationSet,
        update_mask: FieldMask,
        *,
        request_id: Optional[str] = None,
    ) -> UpdateMaterializationSetOperation:
        """Updates a materialization set. Supports changing pause settings and deleting materialized features
        from the set.

        Changes are not atomic. Some updates or deletions may succeed even if the operation fails. Individual
        outcomes are available in ``MaterializationSetUpdateProgress``.

        :param materialization_set_id: str
          Server-assigned unique identifier for the materialization set.
        :param materialization_set: :class:`MaterializationSet`
          The desired state of the materialization set. ``materialization_set_id`` identifies the set.

          A request that changes pause settings must leave the same effective ``paused`` value for all
          retained eligible batch members with a cron schedule or table trigger. Streaming and sawtooth
          materializations retain their existing pause settings.
        :param update_mask: FieldMask
          The fields to update, relative to the materialization set. Supported values are
          ``materialized_features``, ``*``, the notifications-only path
          ``materialized_features.*.notifications``, and the pause-only paths
          ``materialized_features.*.cron_schedule_trigger.paused`` and
          ``materialized_features.*.table_trigger.paused``.

          The ``materialized_features`` mask updates retained members and deletes omitted materialized
          features. The ``*`` mask selects all fields of the set and follows the same membership rules. Adding
          members is not supported.

          Broad masks support changing pause and notifications together. Include every member to preserve
          membership. An omitted ``paused`` is reset to ``false``.

          The notifications-only path updates the batch jobs for the supplied members. Identify each member by
          feature name, online store name (for online destinations), and streaming mode, as for pause-only
          paths. Omitted notifications clear them for the affected job. Omitted members stay in the set. Other
          fields are ignored. This path cannot be combined with broad or pause-only paths.

          Pause-only paths may be combined with each other, but cannot be mixed with ``materialized_features``
          or ``*``, whose omitted-member semantics differ. Each supplied member identifies an existing member
          by feature name, online store name (for online destinations), and streaming mode. Supply its
          matching cron or table trigger with ``paused``; other settings need not be supplied and are ignored.
          The wildcard addresses supplied members, not array positions. Omitted members are unchanged, never
          deleted. Adding members or changing trigger types is not supported. A selected, omitted ``paused``
          means ``false``. Eligible automatic batch members must have a uniform pause value. Streaming and
          sawtooth members are unchanged by pause updates.

          Fields outside the mask are unchanged. With broad masks, trigger types and settings other than
          ``paused`` must remain unchanged in the request.
        :param request_id: str (optional)
          Idempotency token for the request. A second request carrying a token that has already been used
          returns the operation the first one created, whatever state it reached, and changes nothing further.
          The token is not checked against the rest of the request. Omit it and each request updates
          independently.

        :returns: :class:`Operation`
        """

        if request_id is None or request_id == "":
            request_id = str(uuid.uuid4())
        body = materialization_set.as_dict()
        query = {}
        if request_id is not None:
            query["request_id"] = request_id
        if update_mask is not None:
            query["update_mask"] = update_mask.ToJsonString()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH",
            f"/api/2.0/feature-engineering/materialization-sets/{materialization_set_id}",
            query=query,
            body=body,
            headers=headers,
        )
        operation = Operation.from_dict(res)
        return UpdateMaterializationSetOperation(self, operation)

    def update_materialized_feature(
        self, materialized_feature_id: str, materialized_feature: MaterializedFeature, update_mask: str
    ) -> MaterializedFeature:
        """Updates a materialized feature.

        :param materialized_feature_id: str
          Server-assigned unique identifier for the materialized feature.
        :param materialized_feature: :class:`MaterializedFeature`
          The materialized feature to update.
        :param update_mask: str
          The fields to update. Only ``pipeline_schedule_state`` is supported.

        :returns: :class:`MaterializedFeature`
        """

        body = materialized_feature.as_dict()
        query = {}
        if update_mask is not None:
            query["update_mask"] = update_mask
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH",
            f"/api/2.0/feature-engineering/materialized-features/{materialized_feature_id}",
            query=query,
            body=body,
            headers=headers,
        )
        return MaterializedFeature.from_dict(res)

    def update_stream(self, name: str, stream: Stream, update_mask: FieldMask) -> Stream:
        """Update a Stream. Only fields listed in ``update_mask`` are mutated.

        :param name: str
          Full three-part (catalog.schema.stream) name of the stream.
        :param stream: :class:`Stream`
          The Stream to update.
        :param update_mask: FieldMask
          The list of fields to update.

        :returns: :class:`Stream`
        """

        body = stream.as_dict()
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

        res = self._api.do(
            "PATCH", f"/api/2.0/feature-engineering/streams/{name}", query=query, body=body, headers=headers
        )
        return Stream.from_dict(res)


class BackfillFeaturesOperation:
    """Long-running operation for backfill_features"""

    def __init__(self, impl: FeatureEngineeringAPI, operation: Operation):
        self._impl = impl
        self._operation = operation

    def wait(self, opts: Optional[lro.LroOptions] = None) -> BackfillFeaturesResponse:
        """Wait blocks until the long-running operation is completed. If no timeout is
        specified, this will poll indefinitely. If a timeout is provided and the operation
        didn't finish within the timeout, this function will raise an error of type
        TimeoutError, otherwise returns successful response and any errors encountered.

        :param opts: :class:`LroOptions`
          Timeout options (default: polls indefinitely)

        :returns: :class:`BackfillFeaturesResponse`
        """

        def poll_operation():
            operation = self._impl.get_operation(name=self._operation.name)

            # Update local operation state
            self._operation = operation

            if not operation.done:
                return None, RetryError.continues("operation still in progress")

            if operation.error:
                error_msg = operation.error.message if operation.error.message else "unknown error"
                if operation.error.error_code:
                    error_msg = f"[{operation.error.error_code}] {error_msg}"
                return None, RetryError.halt(Exception(f"operation failed: {error_msg}"))

            # Operation completed successfully, unmarshal response.
            if operation.response is None:
                return None, RetryError.halt(Exception("operation completed but no response available"))

            backfill_features_response = BackfillFeaturesResponse.from_dict(operation.response)

            return backfill_features_response, None

        return poll(poll_operation, timeout=opts.timeout if opts is not None else None)

    def cancel(self):
        """Starts asynchronous cancellation on a long-running operation. The server
        makes a best effort to cancel the operation, but success is not guaranteed.
        """
        self._impl.cancel_operation(name=self._operation.name)

    def name(self) -> str:
        """Name returns the name of the long-running operation. The name is assigned
        by the server and is unique within the service from which the operation is created.

        :returns: str
        """
        return self._operation.name

    def metadata(self) -> BackfillOperationMetadata:
        """Metadata returns metadata associated with the long-running operation.
        If the metadata is not available, the returned metadata is None.

        :returns: :class:`BackfillOperationMetadata` or None
        """
        if self._operation.metadata is None:
            return None

        return BackfillOperationMetadata.from_dict(self._operation.metadata)

    def done(self) -> bool:
        """Done reports whether the long-running operation has completed.

        :returns: bool
        """
        # Refresh the operation state first
        operation = self._impl.get_operation(name=self._operation.name)

        # Update local operation state
        self._operation = operation

        return operation.done


class CreateMaterializationSetOperation:
    """Long-running operation for create_materialization_set"""

    def __init__(self, impl: FeatureEngineeringAPI, operation: Operation):
        self._impl = impl
        self._operation = operation

    def wait(self, opts: Optional[lro.LroOptions] = None) -> MaterializationSet:
        """Wait blocks until the long-running operation is completed. If no timeout is
        specified, this will poll indefinitely. If a timeout is provided and the operation
        didn't finish within the timeout, this function will raise an error of type
        TimeoutError, otherwise returns successful response and any errors encountered.

        :param opts: :class:`LroOptions`
          Timeout options (default: polls indefinitely)

        :returns: :class:`MaterializationSet`
        """

        def poll_operation():
            operation = self._impl.get_operation(name=self._operation.name)

            # Update local operation state
            self._operation = operation

            if not operation.done:
                return None, RetryError.continues("operation still in progress")

            if operation.error:
                error_msg = operation.error.message if operation.error.message else "unknown error"
                if operation.error.error_code:
                    error_msg = f"[{operation.error.error_code}] {error_msg}"
                return None, RetryError.halt(Exception(f"operation failed: {error_msg}"))

            # Operation completed successfully, unmarshal response.
            if operation.response is None:
                return None, RetryError.halt(Exception("operation completed but no response available"))

            materialization_set = MaterializationSet.from_dict(operation.response)

            return materialization_set, None

        return poll(poll_operation, timeout=opts.timeout if opts is not None else None)

    def name(self) -> str:
        """Name returns the name of the long-running operation. The name is assigned
        by the server and is unique within the service from which the operation is created.

        :returns: str
        """
        return self._operation.name

    def metadata(self) -> MaterializationSetOperationMetadata:
        """Metadata returns metadata associated with the long-running operation.
        If the metadata is not available, the returned metadata is None.

        :returns: :class:`MaterializationSetOperationMetadata` or None
        """
        if self._operation.metadata is None:
            return None

        return MaterializationSetOperationMetadata.from_dict(self._operation.metadata)

    def done(self) -> bool:
        """Done reports whether the long-running operation has completed.

        :returns: bool
        """
        # Refresh the operation state first
        operation = self._impl.get_operation(name=self._operation.name)

        # Update local operation state
        self._operation = operation

        return operation.done


class DeleteMaterializationSetOperation:
    """Long-running operation for delete_materialization_set"""

    def __init__(self, impl: FeatureEngineeringAPI, operation: Operation):
        self._impl = impl
        self._operation = operation

    def wait(self, opts: Optional[lro.LroOptions] = None):
        """Wait blocks until the long-running operation is completed. If no timeout is
        specified, this will poll indefinitely. If a timeout is provided and the operation
        didn't finish within the timeout, this function will raise an error of type
        TimeoutError, otherwise returns successful response and any errors encountered.

        :param opts: :class:`LroOptions`
          Timeout options (default: polls indefinitely)

        :returns: :class:`Any /* MISSING TYPE */`
        """

        def poll_operation():
            operation = self._impl.get_operation(name=self._operation.name)

            # Update local operation state
            self._operation = operation

            if not operation.done:
                return None, RetryError.continues("operation still in progress")

            if operation.error:
                error_msg = operation.error.message if operation.error.message else "unknown error"
                if operation.error.error_code:
                    error_msg = f"[{operation.error.error_code}] {error_msg}"
                return None, RetryError.halt(Exception(f"operation failed: {error_msg}"))

            # Operation completed successfully, unmarshal response.
            if operation.response is None:
                return None, RetryError.halt(Exception("operation completed but no response available"))

            return {}, None

        poll(poll_operation, timeout=opts.timeout if opts is not None else None)

    def name(self) -> str:
        """Name returns the name of the long-running operation. The name is assigned
        by the server and is unique within the service from which the operation is created.

        :returns: str
        """
        return self._operation.name

    def metadata(self) -> MaterializationSetOperationMetadata:
        """Metadata returns metadata associated with the long-running operation.
        If the metadata is not available, the returned metadata is None.

        :returns: :class:`MaterializationSetOperationMetadata` or None
        """
        if self._operation.metadata is None:
            return None

        return MaterializationSetOperationMetadata.from_dict(self._operation.metadata)

    def done(self) -> bool:
        """Done reports whether the long-running operation has completed.

        :returns: bool
        """
        # Refresh the operation state first
        operation = self._impl.get_operation(name=self._operation.name)

        # Update local operation state
        self._operation = operation

        return operation.done


class PurgeFeatureEntitiesOperation:
    """Long-running operation for purge_feature_entities"""

    def __init__(self, impl: FeatureEngineeringAPI, operation: Operation):
        self._impl = impl
        self._operation = operation

    def wait(self, opts: Optional[lro.LroOptions] = None) -> PurgeFeatureEntitiesResponse:
        """Wait blocks until the long-running operation is completed. If no timeout is
        specified, this will poll indefinitely. If a timeout is provided and the operation
        didn't finish within the timeout, this function will raise an error of type
        TimeoutError, otherwise returns successful response and any errors encountered.

        :param opts: :class:`LroOptions`
          Timeout options (default: polls indefinitely)

        :returns: :class:`PurgeFeatureEntitiesResponse`
        """

        def poll_operation():
            operation = self._impl.get_operation(name=self._operation.name)

            # Update local operation state
            self._operation = operation

            if not operation.done:
                return None, RetryError.continues("operation still in progress")

            if operation.error:
                error_msg = operation.error.message if operation.error.message else "unknown error"
                if operation.error.error_code:
                    error_msg = f"[{operation.error.error_code}] {error_msg}"
                return None, RetryError.halt(Exception(f"operation failed: {error_msg}"))

            # Operation completed successfully, unmarshal response.
            if operation.response is None:
                return None, RetryError.halt(Exception("operation completed but no response available"))

            purge_feature_entities_response = PurgeFeatureEntitiesResponse.from_dict(operation.response)

            return purge_feature_entities_response, None

        return poll(poll_operation, timeout=opts.timeout if opts is not None else None)

    def name(self) -> str:
        """Name returns the name of the long-running operation. The name is assigned
        by the server and is unique within the service from which the operation is created.

        :returns: str
        """
        return self._operation.name

    def metadata(self) -> PurgeFeatureEntitiesMetadata:
        """Metadata returns metadata associated with the long-running operation.
        If the metadata is not available, the returned metadata is None.

        :returns: :class:`PurgeFeatureEntitiesMetadata` or None
        """
        if self._operation.metadata is None:
            return None

        return PurgeFeatureEntitiesMetadata.from_dict(self._operation.metadata)

    def done(self) -> bool:
        """Done reports whether the long-running operation has completed.

        :returns: bool
        """
        # Refresh the operation state first
        operation = self._impl.get_operation(name=self._operation.name)

        # Update local operation state
        self._operation = operation

        return operation.done


class TriggerMaterializationSetOperation:
    """Long-running operation for trigger_materialization_set"""

    def __init__(self, impl: FeatureEngineeringAPI, operation: Operation):
        self._impl = impl
        self._operation = operation

    def wait(self, opts: Optional[lro.LroOptions] = None) -> TriggerMaterializationSetResponse:
        """Wait blocks until the long-running operation is completed. If no timeout is
        specified, this will poll indefinitely. If a timeout is provided and the operation
        didn't finish within the timeout, this function will raise an error of type
        TimeoutError, otherwise returns successful response and any errors encountered.

        :param opts: :class:`LroOptions`
          Timeout options (default: polls indefinitely)

        :returns: :class:`TriggerMaterializationSetResponse`
        """

        def poll_operation():
            operation = self._impl.get_operation(name=self._operation.name)

            # Update local operation state
            self._operation = operation

            if not operation.done:
                return None, RetryError.continues("operation still in progress")

            if operation.error:
                error_msg = operation.error.message if operation.error.message else "unknown error"
                if operation.error.error_code:
                    error_msg = f"[{operation.error.error_code}] {error_msg}"
                return None, RetryError.halt(Exception(f"operation failed: {error_msg}"))

            # Operation completed successfully, unmarshal response.
            if operation.response is None:
                return None, RetryError.halt(Exception("operation completed but no response available"))

            trigger_materialization_set_response = TriggerMaterializationSetResponse.from_dict(operation.response)

            return trigger_materialization_set_response, None

        return poll(poll_operation, timeout=opts.timeout if opts is not None else None)

    def cancel(self):
        """Starts asynchronous cancellation on a long-running operation. The server
        makes a best effort to cancel the operation, but success is not guaranteed.
        """
        self._impl.cancel_operation(name=self._operation.name)

    def name(self) -> str:
        """Name returns the name of the long-running operation. The name is assigned
        by the server and is unique within the service from which the operation is created.

        :returns: str
        """
        return self._operation.name

    def metadata(self) -> MaterializationSetOperationMetadata:
        """Metadata returns metadata associated with the long-running operation.
        If the metadata is not available, the returned metadata is None.

        :returns: :class:`MaterializationSetOperationMetadata` or None
        """
        if self._operation.metadata is None:
            return None

        return MaterializationSetOperationMetadata.from_dict(self._operation.metadata)

    def done(self) -> bool:
        """Done reports whether the long-running operation has completed.

        :returns: bool
        """
        # Refresh the operation state first
        operation = self._impl.get_operation(name=self._operation.name)

        # Update local operation state
        self._operation = operation

        return operation.done


class UpdateMaterializationSetOperation:
    """Long-running operation for update_materialization_set"""

    def __init__(self, impl: FeatureEngineeringAPI, operation: Operation):
        self._impl = impl
        self._operation = operation

    def wait(self, opts: Optional[lro.LroOptions] = None) -> MaterializationSet:
        """Wait blocks until the long-running operation is completed. If no timeout is
        specified, this will poll indefinitely. If a timeout is provided and the operation
        didn't finish within the timeout, this function will raise an error of type
        TimeoutError, otherwise returns successful response and any errors encountered.

        :param opts: :class:`LroOptions`
          Timeout options (default: polls indefinitely)

        :returns: :class:`MaterializationSet`
        """

        def poll_operation():
            operation = self._impl.get_operation(name=self._operation.name)

            # Update local operation state
            self._operation = operation

            if not operation.done:
                return None, RetryError.continues("operation still in progress")

            if operation.error:
                error_msg = operation.error.message if operation.error.message else "unknown error"
                if operation.error.error_code:
                    error_msg = f"[{operation.error.error_code}] {error_msg}"
                return None, RetryError.halt(Exception(f"operation failed: {error_msg}"))

            # Operation completed successfully, unmarshal response.
            if operation.response is None:
                return None, RetryError.halt(Exception("operation completed but no response available"))

            materialization_set = MaterializationSet.from_dict(operation.response)

            return materialization_set, None

        return poll(poll_operation, timeout=opts.timeout if opts is not None else None)

    def name(self) -> str:
        """Name returns the name of the long-running operation. The name is assigned
        by the server and is unique within the service from which the operation is created.

        :returns: str
        """
        return self._operation.name

    def metadata(self) -> MaterializationSetOperationMetadata:
        """Metadata returns metadata associated with the long-running operation.
        If the metadata is not available, the returned metadata is None.

        :returns: :class:`MaterializationSetOperationMetadata` or None
        """
        if self._operation.metadata is None:
            return None

        return MaterializationSetOperationMetadata.from_dict(self._operation.metadata)

    def done(self) -> bool:
        """Done reports whether the long-running operation has completed.

        :returns: bool
        """
        # Refresh the operation state first
        operation = self._impl.get_operation(name=self._operation.name)

        # Update local operation state
        self._operation = operation

        return operation.done


class FeatureStoreAPI:
    """A feature store is a centralized repository that enables data scientists to find and share features. Using
    a feature store also ensures that the code used to compute feature values is the same during model
    training and when the model is used for inference.

    An online store is a low-latency database used for feature lookup during real-time model inference or
    serve feature for real-time applications."""

    def __init__(self, api_client):
        self._api = api_client

    def create_online_store(self, online_store: OnlineStore) -> OnlineStore:
        """Create an Online Feature Store.

        :param online_store: :class:`OnlineStore`
          Online store to create.

        :returns: :class:`OnlineStore`
        """

        body = online_store.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/feature-store/online-stores", body=body, headers=headers)
        return OnlineStore.from_dict(res)

    def delete_online_store(self, name: str):
        """Delete an Online Feature Store.

        :param name: str
          Name of the online store to delete.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/feature-store/online-stores/{name}", headers=headers)

    def delete_online_table(self, online_table_name: str):
        """Delete online table.

        :param online_table_name: str
          The full three-part (catalog, schema, table) name of the online table.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/feature-store/online-tables/{online_table_name}", headers=headers)

    def get_online_store(self, name: str) -> OnlineStore:
        """Get an Online Feature Store.

        :param name: str
          Name of the online store to get.

        :returns: :class:`OnlineStore`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/feature-store/online-stores/{name}", headers=headers)
        return OnlineStore.from_dict(res)

    def list_online_stores(
        self, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[OnlineStore]:
        """List Online Feature Stores.

        :param page_size: int (optional)
          The maximum number of results to return. Defaults to 100 if not specified.
        :param page_token: str (optional)
          Pagination token to go to the next page based on a previous query.

        :returns: Iterator over :class:`OnlineStore`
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
            json = self._api.do("GET", "/api/2.0/feature-store/online-stores", query=query, headers=headers)
            if "online_stores" in json:
                for v in json["online_stores"]:
                    yield OnlineStore.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def publish_table(self, source_table_name: str, publish_spec: PublishSpec) -> PublishTableResponse:
        """Publish features.

        :param source_table_name: str
          The full three-part (catalog, schema, table) name of the source table.
        :param publish_spec: :class:`PublishSpec`
          The specification for publishing the online table from the source table.

        :returns: :class:`PublishTableResponse`
        """

        body = {}
        if publish_spec is not None:
            body["publish_spec"] = publish_spec.as_dict()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST", f"/api/2.0/feature-store/tables/{source_table_name}/publish", body=body, headers=headers
        )
        return PublishTableResponse.from_dict(res)

    def update_online_store(self, name: str, online_store: OnlineStore, update_mask: str) -> OnlineStore:
        """Update an Online Feature Store.

        This update is not guaranteed to be atomic: when a request changes multiple fields, some may be
        applied while others fail. On a failed response, treat the update as partially applied and retry until
        it succeeds.

        :param name: str
          The name of the online store. This is the unique identifier for the online store.
        :param online_store: :class:`OnlineStore`
          Online store to update.
        :param update_mask: str
          The list of fields to update.

        :returns: :class:`OnlineStore`
        """

        body = online_store.as_dict()
        query = {}
        if update_mask is not None:
            query["update_mask"] = update_mask
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH", f"/api/2.0/feature-store/online-stores/{name}", query=query, body=body, headers=headers
        )
        return OnlineStore.from_dict(res)


class ForecastingAPI:
    """The Forecasting API allows you to create and get serverless forecasting experiments"""

    def __init__(self, api_client):
        self._api = api_client

    def wait_get_experiment_forecasting_succeeded(
        self,
        experiment_id: str,
        timeout=timedelta(minutes=120),
        callback: Optional[Callable[[ForecastingExperiment], None]] = None,
    ) -> ForecastingExperiment:
        deadline = time.time() + timeout.total_seconds()
        target_states = (ForecastingExperimentState.SUCCEEDED,)
        failure_states = (
            ForecastingExperimentState.FAILED,
            ForecastingExperimentState.CANCELLED,
        )
        status_message = "polling..."
        attempt = 1
        while time.time() < deadline:
            poll = self.get_experiment(experiment_id=experiment_id)
            status = poll.state
            status_message = f"current status: {status}"
            if status in target_states:
                return poll
            if callback:
                callback(poll)
            if status in failure_states:
                msg = f"failed to reach SUCCEEDED, got {status}: {status_message}"
                raise OperationFailed(msg)
            prefix = f"experiment_id={experiment_id}"
            sleep = attempt
            if sleep > 10:
                # sleep 10s max per attempt
                sleep = 10
            _LOG.debug(f"{prefix}: ({status}) {status_message} (sleeping ~{sleep}s)")
            time.sleep(sleep + random.random())
            attempt += 1
        raise TimeoutError(f"timed out after {timeout}: {status_message}")

    def create_experiment(
        self,
        train_data_path: str,
        target_column: str,
        time_column: str,
        forecast_granularity: str,
        forecast_horizon: int,
        *,
        custom_weights_column: Optional[str] = None,
        experiment_path: Optional[str] = None,
        future_feature_data_path: Optional[str] = None,
        holiday_regions: Optional[List[str]] = None,
        include_features: Optional[List[str]] = None,
        max_runtime: Optional[int] = None,
        prediction_data_path: Optional[str] = None,
        primary_metric: Optional[str] = None,
        register_to: Optional[str] = None,
        split_column: Optional[str] = None,
        timeseries_identifier_columns: Optional[List[str]] = None,
        training_frameworks: Optional[List[str]] = None,
    ) -> Wait[ForecastingExperiment]:
        """Creates a serverless forecasting experiment. Returns the experiment ID.

        :param train_data_path: str
          The fully qualified path of a Unity Catalog table, formatted as catalog_name.schema_name.table_name,
          used as training data for the forecasting model.
        :param target_column: str
          The column in the input training table used as the prediction target for model training. The values
          in this column are used as the ground truth for model training.
        :param time_column: str
          The column in the input training table that represents each row's timestamp.
        :param forecast_granularity: str
          The time interval between consecutive rows in the time series data. Possible values include: '1
          second', '1 minute', '5 minutes', '10 minutes', '15 minutes', '30 minutes', 'Hourly', 'Daily',
          'Weekly', 'Monthly', 'Quarterly', 'Yearly'.
        :param forecast_horizon: int
          The number of time steps into the future to make predictions, calculated as a multiple of
          forecast_granularity. This value represents how far ahead the model should forecast.
        :param custom_weights_column: str (optional)
          The column in the training table used to customize weights for each time series.
        :param experiment_path: str (optional)
          The path in the workspace to store the created experiment.
        :param future_feature_data_path: str (optional)
          The fully qualified path of a Unity Catalog table, formatted as catalog_name.schema_name.table_name,
          used to store future feature data for predictions.
        :param holiday_regions: List[str] (optional)
          The region code(s) to automatically add holiday features. Currently supports only one region.
        :param include_features: List[str] (optional)
          Specifies the list of feature columns to include in model training. These columns must exist in the
          training data and be of type string, numerical, or boolean. If not specified, no additional features
          will be included. Note: Certain columns are automatically handled:

          - Automatically excluded: split_column, target_column, custom_weights_column.
          - Automatically included: time_column.
        :param max_runtime: int (optional)
          The maximum duration for the experiment in minutes. The experiment stops automatically if it exceeds
          this limit.
        :param prediction_data_path: str (optional)
          The fully qualified path of a Unity Catalog table, formatted as catalog_name.schema_name.table_name,
          used to store predictions.
        :param primary_metric: str (optional)
          The evaluation metric used to optimize the forecasting model.
        :param register_to: str (optional)
          The fully qualified path of a Unity Catalog model, formatted as catalog_name.schema_name.model_name,
          used to store the best model.
        :param split_column: str (optional)
          // The column in the training table used for custom data splits. Values must be 'train', 'validate',
          or 'test'.
        :param timeseries_identifier_columns: List[str] (optional)
          The column in the training table used to group the dataset for predicting individual time series.
        :param training_frameworks: List[str] (optional)
          List of frameworks to include for model tuning. Possible values are 'Prophet', 'ARIMA', 'DeepAR'. An
          empty list includes all supported frameworks.

        :returns:
          Long-running operation waiter for :class:`ForecastingExperiment`.
          See :method:wait_get_experiment_forecasting_succeeded for more details.
        """

        body = {}
        if custom_weights_column is not None:
            body["custom_weights_column"] = custom_weights_column
        if experiment_path is not None:
            body["experiment_path"] = experiment_path
        if forecast_granularity is not None:
            body["forecast_granularity"] = forecast_granularity
        if forecast_horizon is not None:
            body["forecast_horizon"] = forecast_horizon
        if future_feature_data_path is not None:
            body["future_feature_data_path"] = future_feature_data_path
        if holiday_regions is not None:
            body["holiday_regions"] = [v for v in holiday_regions]
        if include_features is not None:
            body["include_features"] = [v for v in include_features]
        if max_runtime is not None:
            body["max_runtime"] = max_runtime
        if prediction_data_path is not None:
            body["prediction_data_path"] = prediction_data_path
        if primary_metric is not None:
            body["primary_metric"] = primary_metric
        if register_to is not None:
            body["register_to"] = register_to
        if split_column is not None:
            body["split_column"] = split_column
        if target_column is not None:
            body["target_column"] = target_column
        if time_column is not None:
            body["time_column"] = time_column
        if timeseries_identifier_columns is not None:
            body["timeseries_identifier_columns"] = [v for v in timeseries_identifier_columns]
        if train_data_path is not None:
            body["train_data_path"] = train_data_path
        if training_frameworks is not None:
            body["training_frameworks"] = [v for v in training_frameworks]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        op_response = self._api.do("POST", "/api/2.0/automl/create-forecasting-experiment", body=body, headers=headers)
        return Wait(
            self.wait_get_experiment_forecasting_succeeded,
            response=CreateForecastingExperimentResponse.from_dict(op_response),
            experiment_id=op_response["experiment_id"],
        )

    def create_experiment_and_wait(
        self,
        train_data_path: str,
        target_column: str,
        time_column: str,
        forecast_granularity: str,
        forecast_horizon: int,
        *,
        custom_weights_column: Optional[str] = None,
        experiment_path: Optional[str] = None,
        future_feature_data_path: Optional[str] = None,
        holiday_regions: Optional[List[str]] = None,
        include_features: Optional[List[str]] = None,
        max_runtime: Optional[int] = None,
        prediction_data_path: Optional[str] = None,
        primary_metric: Optional[str] = None,
        register_to: Optional[str] = None,
        split_column: Optional[str] = None,
        timeseries_identifier_columns: Optional[List[str]] = None,
        training_frameworks: Optional[List[str]] = None,
        timeout=timedelta(minutes=120),
    ) -> ForecastingExperiment:
        return self.create_experiment(
            custom_weights_column=custom_weights_column,
            experiment_path=experiment_path,
            forecast_granularity=forecast_granularity,
            forecast_horizon=forecast_horizon,
            future_feature_data_path=future_feature_data_path,
            holiday_regions=holiday_regions,
            include_features=include_features,
            max_runtime=max_runtime,
            prediction_data_path=prediction_data_path,
            primary_metric=primary_metric,
            register_to=register_to,
            split_column=split_column,
            target_column=target_column,
            time_column=time_column,
            timeseries_identifier_columns=timeseries_identifier_columns,
            train_data_path=train_data_path,
            training_frameworks=training_frameworks,
        ).result(timeout=timeout)

    def get_experiment(self, experiment_id: str) -> ForecastingExperiment:
        """Public RPC to get forecasting experiment

        :param experiment_id: str
          The unique ID of a forecasting experiment

        :returns: :class:`ForecastingExperiment`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/automl/get-forecasting-experiment/{experiment_id}", headers=headers)
        return ForecastingExperiment.from_dict(res)


class MaterializedFeaturesAPI:
    """Materialized Features are columns in tables and views that can be directly used as features to train and
    serve ML models."""

    def __init__(self, api_client):
        self._api = api_client

    def create_feature_tag(self, table_name: str, feature_name: str, feature_tag: FeatureTag) -> FeatureTag:
        """Creates a FeatureTag.

        :param table_name: str
        :param feature_name: str
        :param feature_tag: :class:`FeatureTag`

        :returns: :class:`FeatureTag`
        """

        body = feature_tag.as_dict()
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
            f"/api/2.0/feature-store/feature-tables/{table_name}/features/{feature_name}/tags",
            body=body,
            headers=headers,
        )
        return FeatureTag.from_dict(res)

    def delete_feature_tag(self, table_name: str, feature_name: str, key: str):
        """Deletes a FeatureTag.

        :param table_name: str
          The name of the feature table.
        :param feature_name: str
          The name of the feature within the feature table.
        :param key: str
          The key of the tag to delete.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do(
            "DELETE",
            f"/api/2.0/feature-store/feature-tables/{table_name}/features/{feature_name}/tags/{key}",
            headers=headers,
        )

    def get_feature_lineage(self, table_name: str, feature_name: str) -> FeatureLineage:
        """Get Feature Lineage.

        :param table_name: str
          The full name of the feature table in Unity Catalog.
        :param feature_name: str
          The name of the feature.

        :returns: :class:`FeatureLineage`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/feature-store/feature-tables/{table_name}/features/{feature_name}/lineage",
            headers=headers,
        )
        return FeatureLineage.from_dict(res)

    def get_feature_tag(self, table_name: str, feature_name: str, key: str) -> FeatureTag:
        """Gets a FeatureTag.

        :param table_name: str
        :param feature_name: str
        :param key: str

        :returns: :class:`FeatureTag`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.0/feature-store/feature-tables/{table_name}/features/{feature_name}/tags/{key}",
            headers=headers,
        )
        return FeatureTag.from_dict(res)

    def list_feature_tags(
        self, table_name: str, feature_name: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[FeatureTag]:
        """Lists FeatureTags.

        :param table_name: str
        :param feature_name: str
        :param page_size: int (optional)
          The maximum number of results to return.
        :param page_token: str (optional)
          Pagination token to go to the next page based on a previous query.

        :returns: Iterator over :class:`FeatureTag`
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
                f"/api/2.0/feature-store/feature-tables/{table_name}/features/{feature_name}/tags",
                query=query,
                headers=headers,
            )
            if "feature_tags" in json:
                for v in json["feature_tags"]:
                    yield FeatureTag.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update_feature_tag(
        self,
        table_name: str,
        feature_name: str,
        key: str,
        feature_tag: FeatureTag,
        *,
        update_mask: Optional[str] = None,
    ) -> FeatureTag:
        """Updates a FeatureTag.

        :param table_name: str
        :param feature_name: str
        :param key: str
        :param feature_tag: :class:`FeatureTag`
        :param update_mask: str (optional)
          The list of fields to update.

        :returns: :class:`FeatureTag`
        """

        body = feature_tag.as_dict()
        query = {}
        if update_mask is not None:
            query["update_mask"] = update_mask
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH",
            f"/api/2.0/feature-store/feature-tables/{table_name}/features/{feature_name}/tags/{key}",
            query=query,
            body=body,
            headers=headers,
        )
        return FeatureTag.from_dict(res)


class ModelRegistryAPI:
    """Note: This API reference documents APIs for the Workspace Model Registry. Databricks recommends using
    [Models in Unity Catalog](/api/workspace/registeredmodels) instead. Models in Unity Catalog provides
    centralized model governance, cross-workspace access, lineage, and deployment. Workspace Model Registry
    will be deprecated in the future.

    The Workspace Model Registry is a centralized model repository and a UI and set of APIs that enable you to
    manage the full lifecycle of MLflow Models."""

    def __init__(self, api_client):
        self._api = api_client

    def approve_transition_request(
        self, name: str, version: str, stage: str, archive_existing_versions: bool, *, comment: Optional[str] = None
    ) -> ApproveTransitionRequestResponse:
        """Approves a model version stage transition request.

        :param name: str
          Name of the model.
        :param version: str
          Version of the model.
        :param stage: str
          Target stage of the transition. Valid values are:

          - ``None``: The initial stage of a model version.
          - ``Staging``: Staging or pre-production stage.
          - ``Production``: Production stage.
          - ``Archived``: Archived stage.
        :param archive_existing_versions: bool
          Specifies whether to archive all current model versions in the target stage.
        :param comment: str (optional)
          User-provided comment on the action.

        :returns: :class:`ApproveTransitionRequestResponse`
        """

        body = {}
        if archive_existing_versions is not None:
            body["archive_existing_versions"] = archive_existing_versions
        if comment is not None:
            body["comment"] = comment
        if name is not None:
            body["name"] = name
        if stage is not None:
            body["stage"] = stage
        if version is not None:
            body["version"] = version
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/transition-requests/approve", body=body, headers=headers)
        return ApproveTransitionRequestResponse.from_dict(res)

    def create_comment(self, name: str, version: str, comment: str) -> CreateCommentResponse:
        """Posts a comment on a model version. A comment can be submitted either by a user or programmatically to
        display relevant information about the model. For example, test results or deployment errors.

        :param name: str
          Name of the model.
        :param version: str
          Version of the model.
        :param comment: str
          User-provided comment on the action.

        :returns: :class:`CreateCommentResponse`
        """

        body = {}
        if comment is not None:
            body["comment"] = comment
        if name is not None:
            body["name"] = name
        if version is not None:
            body["version"] = version
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/comments/create", body=body, headers=headers)
        return CreateCommentResponse.from_dict(res)

    def create_model(
        self, name: str, *, description: Optional[str] = None, tags: Optional[List[ModelTag]] = None
    ) -> CreateModelResponse:
        """Creates a new registered model with the name specified in the request body. Throws
        ``RESOURCE_ALREADY_EXISTS`` if a registered model with the given name exists.

        :param name: str
          Register models under this name
        :param description: str (optional)
          Optional description for registered model.
        :param tags: List[:class:`ModelTag`] (optional)
          Additional metadata for registered model.

        :returns: :class:`CreateModelResponse`
        """

        body = {}
        if description is not None:
            body["description"] = description
        if name is not None:
            body["name"] = name
        if tags is not None:
            body["tags"] = [v.as_dict() for v in tags]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/registered-models/create", body=body, headers=headers)
        return CreateModelResponse.from_dict(res)

    def create_model_version(
        self,
        name: str,
        source: str,
        *,
        description: Optional[str] = None,
        run_id: Optional[str] = None,
        run_link: Optional[str] = None,
        tags: Optional[List[ModelVersionTag]] = None,
    ) -> CreateModelVersionResponse:
        """Creates a model version.

        :param name: str
          Name of the existing registered model to create the version under.
        :param source: str
          URI of the model artifacts to register, such as the artifact path of an MLflow run or a
          ``models:/<model_name>/<version>`` URI of an existing ``READY`` model version. The registry copies
          the artifacts asynchronously, so the new version starts in ``PENDING_REGISTRATION`` status.
        :param description: str (optional)
          Description of the model version.
        :param run_id: str (optional)
          ID of the MLflow run that produced the model artifacts, if ``source`` comes from a run in the MLflow
          tracking server. The ID is at most 32 characters long.
        :param run_link: str (optional)
          MLflow run link - this is the exact link of the run that generated this model version, potentially
          hosted at another instance of MLflow.
        :param tags: List[:class:`ModelVersionTag`] (optional)
          Tags to set on the new model version.

        :returns: :class:`CreateModelVersionResponse`
        """

        body = {}
        if description is not None:
            body["description"] = description
        if name is not None:
            body["name"] = name
        if run_id is not None:
            body["run_id"] = run_id
        if run_link is not None:
            body["run_link"] = run_link
        if source is not None:
            body["source"] = source
        if tags is not None:
            body["tags"] = [v.as_dict() for v in tags]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/model-versions/create", body=body, headers=headers)
        return CreateModelVersionResponse.from_dict(res)

    def create_transition_request(
        self, name: str, version: str, stage: str, *, comment: Optional[str] = None
    ) -> CreateTransitionRequestResponse:
        """Creates a model version stage transition request.

        :param name: str
          Name of the model.
        :param version: str
          Version of the model.
        :param stage: str
          Target stage of the transition. Valid values are:

          - ``None``: The initial stage of a model version.
          - ``Staging``: Staging or pre-production stage.
          - ``Production``: Production stage.
          - ``Archived``: Archived stage.
        :param comment: str (optional)
          User-provided comment on the action.

        :returns: :class:`CreateTransitionRequestResponse`
        """

        body = {}
        if comment is not None:
            body["comment"] = comment
        if name is not None:
            body["name"] = name
        if stage is not None:
            body["stage"] = stage
        if version is not None:
            body["version"] = version
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/transition-requests/create", body=body, headers=headers)
        return CreateTransitionRequestResponse.from_dict(res)

    def create_webhook(
        self,
        events: List[RegistryWebhookEvent],
        *,
        description: Optional[str] = None,
        http_url_spec: Optional[HttpUrlSpec] = None,
        job_spec: Optional[JobSpec] = None,
        model_name: Optional[str] = None,
        status: Optional[RegistryWebhookStatus] = None,
    ) -> CreateWebhookResponse:
        """**NOTE:** This endpoint is in Public Preview. Creates a registry webhook.

        :param events: List[:class:`RegistryWebhookEvent`]
          Events that can trigger a registry webhook:

          - ``MODEL_VERSION_CREATED``: A new model version was created for the associated model.
          - ``MODEL_VERSION_TRANSITIONED_STAGE``: A model version’s stage was changed.
          - ``TRANSITION_REQUEST_CREATED``: A user requested a model version’s stage be transitioned.
          - ``COMMENT_CREATED``: A user wrote a comment on a registered model.
          - ``REGISTERED_MODEL_CREATED``: A new registered model was created. This event type can only be
            specified for a registry-wide webhook, which can be created by not specifying a model name in the
            create request.
          - ``MODEL_VERSION_TAG_SET``: A user set a tag on the model version.
          - ``MODEL_VERSION_TRANSITIONED_TO_STAGING``: A model version was transitioned to staging.
          - ``MODEL_VERSION_TRANSITIONED_TO_PRODUCTION``: A model version was transitioned to production.
          - ``MODEL_VERSION_TRANSITIONED_TO_ARCHIVED``: A model version was archived.
          - ``TRANSITION_REQUEST_TO_STAGING_CREATED``: A user requested a model version be transitioned to
            staging.
          - ``TRANSITION_REQUEST_TO_PRODUCTION_CREATED``: A user requested a model version be transitioned to
            production.
          - ``TRANSITION_REQUEST_TO_ARCHIVED_CREATED``: A user requested a model version be archived.
        :param description: str (optional)
          User-specified description for the webhook.
        :param http_url_spec: :class:`HttpUrlSpec` (optional)
          External HTTPS URL called on event trigger (by using a POST request).
        :param job_spec: :class:`JobSpec` (optional)
          ID of the job that the webhook runs.
        :param model_name: str (optional)
          If model name is not specified, a registry-wide webhook is created that listens for the specified
          events across all versions of all registered models.
        :param status: :class:`RegistryWebhookStatus` (optional)
          Enable or disable triggering the webhook, or put the webhook into test mode. The default is
          ``ACTIVE``:

          - ``ACTIVE``: Webhook is triggered when an associated event happens.
          - ``DISABLED``: Webhook is not triggered.
          - ``TEST_MODE``: Webhook can be triggered through the test endpoint, but is not triggered on a real
            event.

        :returns: :class:`CreateWebhookResponse`
        """

        body = {}
        if description is not None:
            body["description"] = description
        if events is not None:
            body["events"] = [v.value for v in events]
        if http_url_spec is not None:
            body["http_url_spec"] = http_url_spec.as_dict()
        if job_spec is not None:
            body["job_spec"] = job_spec.as_dict()
        if model_name is not None:
            body["model_name"] = model_name
        if status is not None:
            body["status"] = status.value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/registry-webhooks/create", body=body, headers=headers)
        return CreateWebhookResponse.from_dict(res)

    def delete_comment(self, id: str):
        """Deletes a comment on a model version.

        :param id: str
          Unique identifier of an activity


        """

        query = {}
        if id is not None:
            query["id"] = id
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", "/api/2.0/mlflow/comments/delete", query=query, headers=headers)

    def delete_model(self, name: str):
        """Deletes a registered model.

        :param name: str
          Registered model unique name identifier.


        """

        query = {}
        if name is not None:
            query["name"] = name
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", "/api/2.0/mlflow/registered-models/delete", query=query, headers=headers)

    def delete_model_tag(self, name: str, key: str):
        """Deletes the tag for a registered model.

        :param name: str
          Name of the registered model that the tag was logged under.
        :param key: str
          Name of the tag. The name must be an exact match; wild-card deletion is not supported. Maximum size
          is 250 bytes.


        """

        query = {}
        if key is not None:
            query["key"] = key
        if name is not None:
            query["name"] = name
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", "/api/2.0/mlflow/registered-models/delete-tag", query=query, headers=headers)

    def delete_model_version(self, name: str, version: str):
        """Deletes a model version.

        :param name: str
          Name of the registered model
        :param version: str
          Model version number


        """

        query = {}
        if name is not None:
            query["name"] = name
        if version is not None:
            query["version"] = version
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", "/api/2.0/mlflow/model-versions/delete", query=query, headers=headers)

    def delete_model_version_tag(self, name: str, version: str, key: str):
        """Deletes a model version tag.

        :param name: str
          Name of the registered model that the tag was logged under.
        :param version: str
          Model version number that the tag was logged under.
        :param key: str
          Name of the tag. The name must be an exact match; wild-card deletion is not supported. Maximum size
          is 250 bytes.


        """

        query = {}
        if key is not None:
            query["key"] = key
        if name is not None:
            query["name"] = name
        if version is not None:
            query["version"] = version
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", "/api/2.0/mlflow/model-versions/delete-tag", query=query, headers=headers)

    def delete_transition_request(
        self, name: str, version: str, stage: str, creator: str, *, comment: Optional[str] = None
    ) -> DeleteTransitionRequestResponse:
        """Cancels a model version stage transition request.

        :param name: str
          Name of the model.
        :param version: str
          Version of the model.
        :param stage: str
          Target stage of the transition request. Valid values are:

          - ``None``: The initial stage of a model version.
          - ``Staging``: Staging or pre-production stage.
          - ``Production``: Production stage.
          - ``Archived``: Archived stage.
        :param creator: str
          Username of the user who created this request. Of the transition requests matching the specified
          details, only the one transition created by this user will be deleted.
        :param comment: str (optional)
          User-provided comment on the action.

        :returns: :class:`DeleteTransitionRequestResponse`
        """

        query = {}
        if comment is not None:
            query["comment"] = comment
        if creator is not None:
            query["creator"] = creator
        if name is not None:
            query["name"] = name
        if stage is not None:
            query["stage"] = stage
        if version is not None:
            query["version"] = version
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("DELETE", "/api/2.0/mlflow/transition-requests/delete", query=query, headers=headers)
        return DeleteTransitionRequestResponse.from_dict(res)

    def delete_webhook(self, id: str):
        """**NOTE:** This endpoint is in Public Preview. Deletes a registry webhook.

        :param id: str
          Webhook ID required to delete a registry webhook.


        """

        query = {}
        if id is not None:
            query["id"] = id
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", "/api/2.0/mlflow/registry-webhooks/delete", query=query, headers=headers)

    def get_latest_versions(self, name: str, *, stages: Optional[List[str]] = None) -> Iterator[ModelVersion]:
        """Gets the latest version of a registered model.

        :param name: str
          Registered model unique name identifier.
        :param stages: List[str] (optional)
          List of stages.

        :returns: Iterator over :class:`ModelVersion`
        """

        body = {}
        if name is not None:
            body["name"] = name
        if stages is not None:
            body["stages"] = [v for v in stages]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        json = self._api.do("POST", "/api/2.0/mlflow/registered-models/get-latest-versions", body=body, headers=headers)
        parsed = GetLatestVersionsResponse.from_dict(json).model_versions
        return parsed if parsed is not None else []

    def get_model(self, name: str) -> GetModelResponse:
        """Get the details of a model. This is a Databricks workspace version of the `MLflow endpoint
        <https://www.mlflow.org/docs/latest/rest-api.html#get-registeredmodel>`__ that also returns the
        model's Databricks workspace ID and the permission level of the requesting user on the model.

        :param name: str
          Registered model unique name identifier.

        :returns: :class:`GetModelResponse`
        """

        query = {}
        if name is not None:
            query["name"] = name
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", "/api/2.0/mlflow/databricks/registered-models/get", query=query, headers=headers)
        return GetModelResponse.from_dict(res)

    def get_model_version(self, name: str, version: str) -> GetModelVersionResponse:
        """Get a model version.

        :param name: str
          Name of the registered model
        :param version: str
          Model version number

        :returns: :class:`GetModelVersionResponse`
        """

        query = {}
        if name is not None:
            query["name"] = name
        if version is not None:
            query["version"] = version
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", "/api/2.0/mlflow/model-versions/get", query=query, headers=headers)
        return GetModelVersionResponse.from_dict(res)

    def get_model_version_download_uri(self, name: str, version: str) -> GetModelVersionDownloadUriResponse:
        """Gets a URI to download the model version.

        :param name: str
          Name of the registered model
        :param version: str
          Model version number

        :returns: :class:`GetModelVersionDownloadUriResponse`
        """

        query = {}
        if name is not None:
            query["name"] = name
        if version is not None:
            query["version"] = version
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", "/api/2.0/mlflow/model-versions/get-download-uri", query=query, headers=headers)
        return GetModelVersionDownloadUriResponse.from_dict(res)

    def get_permission_levels(self, registered_model_id: str) -> GetRegisteredModelPermissionLevelsResponse:
        """Gets the permission levels that a user can have on an object.

        :param registered_model_id: str
          The registered model for which to get or manage permissions.

        :returns: :class:`GetRegisteredModelPermissionLevelsResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET", f"/api/2.0/permissions/registered-models/{registered_model_id}/permissionLevels", headers=headers
        )
        return GetRegisteredModelPermissionLevelsResponse.from_dict(res)

    def get_permissions(self, registered_model_id: str) -> RegisteredModelPermissions:
        """Gets the permissions of a registered model. Registered models can inherit permissions from their root
        object.

        :param registered_model_id: str
          The registered model for which to get or manage permissions.

        :returns: :class:`RegisteredModelPermissions`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/permissions/registered-models/{registered_model_id}", headers=headers)
        return RegisteredModelPermissions.from_dict(res)

    def list_models(self, *, max_results: Optional[int] = None, page_token: Optional[str] = None) -> Iterator[Model]:
        """Lists all available registered models, up to the limit specified in **max_results**.

        :param max_results: int (optional)
          Maximum number of registered models desired. Max threshold is 1000.
        :param page_token: str (optional)
          Pagination token to go to the next page based on a previous query.

        :returns: Iterator over :class:`Model`
        """

        query = {}
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.0/mlflow/registered-models/list", query=query, headers=headers)
            if "registered_models" in json:
                for v in json["registered_models"]:
                    yield Model.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_transition_requests(self, name: str, version: str) -> Iterator[Activity]:
        """Gets a list of all open stage transition requests for the model version.

        :param name: str
          Name of the registered model.
        :param version: str
          Version of the model.

        :returns: Iterator over :class:`Activity`
        """

        query = {}
        if name is not None:
            query["name"] = name
        if version is not None:
            query["version"] = version
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        json = self._api.do("GET", "/api/2.0/mlflow/transition-requests/list", query=query, headers=headers)
        parsed = ListTransitionRequestsResponse.from_dict(json).requests
        return parsed if parsed is not None else []

    def list_webhooks(
        self,
        *,
        events: Optional[List[RegistryWebhookEvent]] = None,
        max_results: Optional[int] = None,
        model_name: Optional[str] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[RegistryWebhook]:
        """**NOTE:** This endpoint is in Public Preview. Lists all registry webhooks.

        :param events: List[:class:`RegistryWebhookEvent`] (optional)
          Events that trigger the webhook.

          - ``MODEL_VERSION_CREATED``: A new model version was created for the associated model.
          - ``MODEL_VERSION_TRANSITIONED_STAGE``: A model version’s stage was changed.
          - ``TRANSITION_REQUEST_CREATED``: A user requested a model version’s stage be transitioned.
          - ``COMMENT_CREATED``: A user wrote a comment on a registered model.
          - ``REGISTERED_MODEL_CREATED``: A new registered model was created. This event type can only be
            specified for a registry-wide webhook, which can be created by not specifying a model name in the
            create request.
          - ``MODEL_VERSION_TAG_SET``: A user set a tag on the model version.
          - ``MODEL_VERSION_TRANSITIONED_TO_STAGING``: A model version was transitioned to staging.
          - ``MODEL_VERSION_TRANSITIONED_TO_PRODUCTION``: A model version was transitioned to production.
          - ``MODEL_VERSION_TRANSITIONED_TO_ARCHIVED``: A model version was archived.
          - ``TRANSITION_REQUEST_TO_STAGING_CREATED``: A user requested a model version be transitioned to
            staging.
          - ``TRANSITION_REQUEST_TO_PRODUCTION_CREATED``: A user requested a model version be transitioned to
            production.
          - ``TRANSITION_REQUEST_TO_ARCHIVED_CREATED``: A user requested a model version be archived.

          If ``events`` is specified, any webhook with one or more of the specified trigger events is included
          in the output. If ``events`` is not specified, webhooks of all event types are included in the
          output.
        :param max_results: int (optional)
        :param model_name: str (optional)
          Registered model name If not specified, all webhooks associated with the specified events are
          listed, regardless of their associated model.
        :param page_token: str (optional)
          Token indicating the page of artifact results to fetch

        :returns: Iterator over :class:`RegistryWebhook`
        """

        query = {}
        if events is not None:
            query["events"] = [v.value for v in events]
        if max_results is not None:
            query["max_results"] = max_results
        if model_name is not None:
            query["model_name"] = model_name
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.0/mlflow/registry-webhooks/list", query=query, headers=headers)
            if "webhooks" in json:
                for v in json["webhooks"]:
                    yield RegistryWebhook.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def reject_transition_request(
        self, name: str, version: str, stage: str, *, comment: Optional[str] = None
    ) -> RejectTransitionRequestResponse:
        """Rejects a model version stage transition request.

        :param name: str
          Name of the model.
        :param version: str
          Version of the model.
        :param stage: str
          Target stage of the transition. Valid values are:

          - ``None``: The initial stage of a model version.
          - ``Staging``: Staging or pre-production stage.
          - ``Production``: Production stage.
          - ``Archived``: Archived stage.
        :param comment: str (optional)
          User-provided comment on the action.

        :returns: :class:`RejectTransitionRequestResponse`
        """

        body = {}
        if comment is not None:
            body["comment"] = comment
        if name is not None:
            body["name"] = name
        if stage is not None:
            body["stage"] = stage
        if version is not None:
            body["version"] = version
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/transition-requests/reject", body=body, headers=headers)
        return RejectTransitionRequestResponse.from_dict(res)

    def rename_model(self, name: str, *, new_name: Optional[str] = None) -> RenameModelResponse:
        """Renames a registered model.

        :param name: str
          Registered model unique name identifier.
        :param new_name: str (optional)
          If provided, updates the name for this ``registered_model``.

        :returns: :class:`RenameModelResponse`
        """

        body = {}
        if name is not None:
            body["name"] = name
        if new_name is not None:
            body["new_name"] = new_name
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/registered-models/rename", body=body, headers=headers)
        return RenameModelResponse.from_dict(res)

    def search_model_versions(
        self,
        *,
        filter: Optional[str] = None,
        max_results: Optional[int] = None,
        order_by: Optional[List[str]] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[ModelVersion]:
        """Searches for specific model versions based on the supplied **filter**.

        :param filter: str (optional)
          Filter condition on ``name``, ``run_id``, ``source`` or ``tags.<key>``. The filter must constrain at
          least one of ``name``, ``run_id`` or ``source``. Conditions use ``=``, ``!=``, ``LIKE`` or
          ``ILIKE``, and ``run_id`` also supports ``IN``. String values are wrapped in single quotes, and
          several conditions can be combined with ``AND``.
        :param max_results: int (optional)
          Maximum number of models desired. Max threshold is 10K.
        :param order_by: List[str] (optional)
          Columns to order the results by, each given as ``name``, ``version``, ``current_stage`` or
          ``last_updated_timestamp`` with an optional ``ASC`` or ``DESC`` suffix, where ``ASC`` is the
          default. Tiebreaks are done by latest stage transition timestamp, followed by name ASC, followed by
          version DESC.
        :param page_token: str (optional)
          Pagination token to go to next page based on previous search query.

        :returns: Iterator over :class:`ModelVersion`
        """

        query = {}
        if filter is not None:
            query["filter"] = filter
        if max_results is not None:
            query["max_results"] = max_results
        if order_by is not None:
            query["order_by"] = [v for v in order_by]
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.0/mlflow/model-versions/search", query=query, headers=headers)
            if "model_versions" in json:
                for v in json["model_versions"]:
                    yield ModelVersion.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def search_models(
        self,
        *,
        filter: Optional[str] = None,
        max_results: Optional[int] = None,
        order_by: Optional[List[str]] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[Model]:
        """Search for registered models based on the specified **filter**.

        :param filter: str (optional)
          String filter condition, like "name LIKE 'my-model-name'". Interpreted in the backend automatically
          as "name LIKE '%my-model-name%'". Single boolean condition, with string values wrapped in single
          quotes.
        :param max_results: int (optional)
          Maximum number of models desired. Default is 100. Max threshold is 1000.
        :param order_by: List[str] (optional)
          List of columns for ordering search results, which can include model name and last updated timestamp
          with an optional "DESC" or "ASC" annotation, where "ASC" is the default. Tiebreaks are done by model
          name ASC.
        :param page_token: str (optional)
          Pagination token to go to the next page based on a previous search query.

        :returns: Iterator over :class:`Model`
        """

        query = {}
        if filter is not None:
            query["filter"] = filter
        if max_results is not None:
            query["max_results"] = max_results
        if order_by is not None:
            query["order_by"] = [v for v in order_by]
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.0/mlflow/registered-models/search", query=query, headers=headers)
            if "registered_models" in json:
                for v in json["registered_models"]:
                    yield Model.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def set_model_tag(self, name: str, key: str, value: str):
        """Sets a tag on a registered model.

        :param name: str
          Unique name of the model.
        :param key: str
          Name of the tag. Maximum size depends on storage backend. If a tag with this name already exists,
          its preexisting value will be replaced by the specified ``value``. All storage backends are
          guaranteed to support key values up to 250 bytes in size.
        :param value: str
          String value of the tag being logged. Maximum size depends on storage backend. All storage backends
          are guaranteed to support key values up to 5000 bytes in size.


        """

        body = {}
        if key is not None:
            body["key"] = key
        if name is not None:
            body["name"] = name
        if value is not None:
            body["value"] = value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/registered-models/set-tag", body=body, headers=headers)

    def set_model_version_tag(self, name: str, version: str, key: str, value: str):
        """Sets a model version tag.

        :param name: str
          Unique name of the model.
        :param version: str
          Model version number.
        :param key: str
          Name of the tag. Maximum size depends on storage backend. If a tag with this name already exists,
          its preexisting value will be replaced by the specified ``value``. All storage backends are
          guaranteed to support key values up to 250 bytes in size.
        :param value: str
          String value of the tag being logged. Maximum size depends on storage backend. All storage backends
          are guaranteed to support key values up to 5000 bytes in size.


        """

        body = {}
        if key is not None:
            body["key"] = key
        if name is not None:
            body["name"] = name
        if value is not None:
            body["value"] = value
        if version is not None:
            body["version"] = version
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("POST", "/api/2.0/mlflow/model-versions/set-tag", body=body, headers=headers)

    def set_permissions(
        self,
        registered_model_id: str,
        *,
        access_control_list: Optional[List[RegisteredModelAccessControlRequest]] = None,
    ) -> RegisteredModelPermissions:
        """Sets permissions on an object, replacing existing permissions if they exist. Deletes all direct
        permissions if none are specified. Objects can inherit permissions from their root object.

        :param registered_model_id: str
          The registered model for which to get or manage permissions.
        :param access_control_list: List[:class:`RegisteredModelAccessControlRequest`] (optional)

        :returns: :class:`RegisteredModelPermissions`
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

        res = self._api.do(
            "PUT", f"/api/2.0/permissions/registered-models/{registered_model_id}", body=body, headers=headers
        )
        return RegisteredModelPermissions.from_dict(res)

    def test_registry_webhook(
        self, id: str, *, event: Optional[RegistryWebhookEvent] = None
    ) -> TestRegistryWebhookResponse:
        """**NOTE:** This endpoint is in Public Preview. Tests a registry webhook.

        :param id: str
          Webhook ID
        :param event: :class:`RegistryWebhookEvent` (optional)
          If ``event`` is specified, the test trigger uses the specified event. If ``event`` is not specified,
          the test trigger uses a randomly chosen event associated with the webhook.

        :returns: :class:`TestRegistryWebhookResponse`
        """

        body = {}
        if event is not None:
            body["event"] = event.value
        if id is not None:
            body["id"] = id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/mlflow/registry-webhooks/test", body=body, headers=headers)
        return TestRegistryWebhookResponse.from_dict(res)

    def transition_stage(
        self, name: str, version: str, stage: str, archive_existing_versions: bool, *, comment: Optional[str] = None
    ) -> TransitionStageResponse:
        """Transition a model version's stage. This is a Databricks workspace version of the `MLflow endpoint
        <https://www.mlflow.org/docs/latest/rest-api.html#transition-modelversion-stage>`__ that also accepts
        a comment associated with the transition to be recorded.

        :param name: str
          Name of the model.
        :param version: str
          Version of the model.
        :param stage: str
          Target stage of the transition. Valid values are:

          - ``None``: The initial stage of a model version.
          - ``Staging``: Staging or pre-production stage.
          - ``Production``: Production stage.
          - ``Archived``: Archived stage.
        :param archive_existing_versions: bool
          Specifies whether to archive all current model versions in the target stage.
        :param comment: str (optional)
          User-provided comment on the action.

        :returns: :class:`TransitionStageResponse`
        """

        body = {}
        if archive_existing_versions is not None:
            body["archive_existing_versions"] = archive_existing_versions
        if comment is not None:
            body["comment"] = comment
        if name is not None:
            body["name"] = name
        if stage is not None:
            body["stage"] = stage
        if version is not None:
            body["version"] = version
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST", "/api/2.0/mlflow/databricks/model-versions/transition-stage", body=body, headers=headers
        )
        return TransitionStageResponse.from_dict(res)

    def update_comment(self, id: str, comment: str) -> UpdateCommentResponse:
        """Post an edit to a comment on a model version.

        :param id: str
          Unique identifier of an activity
        :param comment: str
          User-provided comment on the action.

        :returns: :class:`UpdateCommentResponse`
        """

        body = {}
        if comment is not None:
            body["comment"] = comment
        if id is not None:
            body["id"] = id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", "/api/2.0/mlflow/comments/update", body=body, headers=headers)
        return UpdateCommentResponse.from_dict(res)

    def update_model(self, name: str, *, description: Optional[str] = None) -> UpdateModelResponse:
        """Updates a registered model.

        :param name: str
          Registered model unique name identifier.
        :param description: str (optional)
          If provided, updates the description for this ``registered_model``.

        :returns: :class:`UpdateModelResponse`
        """

        body = {}
        if description is not None:
            body["description"] = description
        if name is not None:
            body["name"] = name
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", "/api/2.0/mlflow/registered-models/update", body=body, headers=headers)
        return UpdateModelResponse.from_dict(res)

    def update_model_version(
        self, name: str, version: str, *, description: Optional[str] = None
    ) -> UpdateModelVersionResponse:
        """Updates the description of a model version.

        :param name: str
          Name of the registered model
        :param version: str
          Model version number
        :param description: str (optional)
          New description for the model version.

        :returns: :class:`UpdateModelVersionResponse`
        """

        body = {}
        if description is not None:
            body["description"] = description
        if name is not None:
            body["name"] = name
        if version is not None:
            body["version"] = version
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", "/api/2.0/mlflow/model-versions/update", body=body, headers=headers)
        return UpdateModelVersionResponse.from_dict(res)

    def update_permissions(
        self,
        registered_model_id: str,
        *,
        access_control_list: Optional[List[RegisteredModelAccessControlRequest]] = None,
    ) -> RegisteredModelPermissions:
        """Updates the permissions on a registered model. Registered models can inherit permissions from their
        root object.

        :param registered_model_id: str
          The registered model for which to get or manage permissions.
        :param access_control_list: List[:class:`RegisteredModelAccessControlRequest`] (optional)

        :returns: :class:`RegisteredModelPermissions`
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

        res = self._api.do(
            "PATCH", f"/api/2.0/permissions/registered-models/{registered_model_id}", body=body, headers=headers
        )
        return RegisteredModelPermissions.from_dict(res)

    def update_webhook(
        self,
        id: str,
        *,
        description: Optional[str] = None,
        events: Optional[List[RegistryWebhookEvent]] = None,
        http_url_spec: Optional[HttpUrlSpec] = None,
        job_spec: Optional[JobSpec] = None,
        status: Optional[RegistryWebhookStatus] = None,
    ) -> UpdateWebhookResponse:
        """**NOTE:** This endpoint is in Public Preview. Updates a registry webhook.

        :param id: str
          Webhook ID
        :param description: str (optional)
          User-specified description for the webhook.
        :param events: List[:class:`RegistryWebhookEvent`] (optional)
          Events that can trigger a registry webhook:

          - ``MODEL_VERSION_CREATED``: A new model version was created for the associated model.
          - ``MODEL_VERSION_TRANSITIONED_STAGE``: A model version’s stage was changed.
          - ``TRANSITION_REQUEST_CREATED``: A user requested a model version’s stage be transitioned.
          - ``COMMENT_CREATED``: A user wrote a comment on a registered model.
          - ``REGISTERED_MODEL_CREATED``: A new registered model was created. This event type can only be
            specified for a registry-wide webhook, which can be created by not specifying a model name in the
            create request.
          - ``MODEL_VERSION_TAG_SET``: A user set a tag on the model version.
          - ``MODEL_VERSION_TRANSITIONED_TO_STAGING``: A model version was transitioned to staging.
          - ``MODEL_VERSION_TRANSITIONED_TO_PRODUCTION``: A model version was transitioned to production.
          - ``MODEL_VERSION_TRANSITIONED_TO_ARCHIVED``: A model version was archived.
          - ``TRANSITION_REQUEST_TO_STAGING_CREATED``: A user requested a model version be transitioned to
            staging.
          - ``TRANSITION_REQUEST_TO_PRODUCTION_CREATED``: A user requested a model version be transitioned to
            production.
          - ``TRANSITION_REQUEST_TO_ARCHIVED_CREATED``: A user requested a model version be archived.
        :param http_url_spec: :class:`HttpUrlSpec` (optional)
        :param job_spec: :class:`JobSpec` (optional)
        :param status: :class:`RegistryWebhookStatus` (optional)

        :returns: :class:`UpdateWebhookResponse`
        """

        body = {}
        if description is not None:
            body["description"] = description
        if events is not None:
            body["events"] = [v.value for v in events]
        if http_url_spec is not None:
            body["http_url_spec"] = http_url_spec.as_dict()
        if id is not None:
            body["id"] = id
        if job_spec is not None:
            body["job_spec"] = job_spec.as_dict()
        if status is not None:
            body["status"] = status.value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", "/api/2.0/mlflow/registry-webhooks/update", body=body, headers=headers)
        return UpdateWebhookResponse.from_dict(res)
