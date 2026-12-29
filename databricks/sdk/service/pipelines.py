# Code generated from OpenAPI specs by Databricks SDK Generator. DO NOT EDIT.
# ruff: noqa: F811, F841
# F401 is intentionally NOT covered: `make fmt` uses `ruff check --fix-only`
# to strip the fat-import header below; ignoring F401 would defeat that.

from __future__ import annotations
from dataclasses import dataclass
from datetime import timedelta
from enum import Enum
from typing import Dict, List, Any, Iterator, Callable, Optional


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
    Wait,
)


from databricks.sdk.service import compute


_LOG = logging.getLogger("databricks.sdk")


# all definitions in this file are in alphabetical order


@dataclass
class AdobeAnalyticsOptions:
    """Adobe Analytics connector options, set in each ``custom_report`` table object's
    connector_options.adobe_analytics_options. aggregation_window, sync_start_date and
    custom_report_options are read per table, not source-wide."""

    aggregation_window: AdobeAnalyticsOptionsAdobeAnalyticsAggregationWindow
    """(Required) Aggregation window selecting the report's leading time dimension."""

    sync_start_date: str
    """(Required) Start date for the initial sync in YYYY-MM-DD format. Must not be in the future."""

    custom_report_options: AdobeAnalyticsOptionsAdobeAnalyticsCustomReportOptions
    """(Required) Custom report definition. Every Adobe Analytics table is a custom report built from
    the report suites, metrics, calculated metrics, dimensions, and segments specified here."""

    def as_dict(self) -> dict:
        """Serializes the AdobeAnalyticsOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aggregation_window is not None:
            body["aggregation_window"] = self.aggregation_window.value
        if self.custom_report_options:
            body["custom_report_options"] = self.custom_report_options.as_dict()
        if self.sync_start_date is not None:
            body["sync_start_date"] = self.sync_start_date
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AdobeAnalyticsOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aggregation_window is not None:
            body["aggregation_window"] = self.aggregation_window
        if self.custom_report_options:
            body["custom_report_options"] = self.custom_report_options
        if self.sync_start_date is not None:
            body["sync_start_date"] = self.sync_start_date
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AdobeAnalyticsOptions:
        """Deserializes the AdobeAnalyticsOptions from a dictionary."""
        return cls(
            aggregation_window=_enum(d, "aggregation_window", AdobeAnalyticsOptionsAdobeAnalyticsAggregationWindow),
            custom_report_options=_from_dict(
                d, "custom_report_options", AdobeAnalyticsOptionsAdobeAnalyticsCustomReportOptions
            ),
            sync_start_date=d.get("sync_start_date", None),
        )


class AdobeAnalyticsOptionsAdobeAnalyticsAggregationWindow(Enum):
    """The report's leading time dimension (aggregation grain)."""

    DAY = "DAY"
    HOUR = "HOUR"
    MONTH = "MONTH"
    QUARTER = "QUARTER"
    WEEK = "WEEK"
    YEAR = "YEAR"


@dataclass
class AdobeAnalyticsOptionsAdobeAnalyticsCustomReportOptions:
    """User-defined custom report for the Adobe Analytics connector. Only supported on table-type
    objects, since a custom report requires a destination table."""

    include_all_report_suites: bool
    """(Required) Whether to run the report against every report suite the credential can access. When
    false, include_specific_report_suites must be set."""

    calculated_metrics: Optional[List[str]] = None
    """(Optional) Calculated metrics to fetch for the report (e.g. "cm<company_id>_<metric_id>")."""

    dimensions: Optional[List[str]] = None
    """(Optional) Dimensions to break down the report (e.g. "variables/mobiledevicetype"). At most
    five."""

    include_specific_report_suites: Optional[List[str]] = None
    """(Optional) Report suites to fetch the report against (e.g. "myreportsuite"). Required when
    include_all_report_suites is false."""

    metrics: Optional[List[str]] = None
    """(Optional) Metrics to fetch for the report (e.g. "metrics/occurrences"). At least one metric or
    calculated metric is required."""

    segments: Optional[List[str]] = None
    """(Optional) Segments to filter the data in the report (e.g. "s<company_id>_<segment_id>")."""

    def as_dict(self) -> dict:
        """Serializes the AdobeAnalyticsOptionsAdobeAnalyticsCustomReportOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.calculated_metrics:
            body["calculated_metrics"] = [v for v in self.calculated_metrics]
        if self.dimensions:
            body["dimensions"] = [v for v in self.dimensions]
        if self.include_all_report_suites is not None:
            body["include_all_report_suites"] = self.include_all_report_suites
        if self.include_specific_report_suites:
            body["include_specific_report_suites"] = [v for v in self.include_specific_report_suites]
        if self.metrics:
            body["metrics"] = [v for v in self.metrics]
        if self.segments:
            body["segments"] = [v for v in self.segments]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AdobeAnalyticsOptionsAdobeAnalyticsCustomReportOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.calculated_metrics:
            body["calculated_metrics"] = self.calculated_metrics
        if self.dimensions:
            body["dimensions"] = self.dimensions
        if self.include_all_report_suites is not None:
            body["include_all_report_suites"] = self.include_all_report_suites
        if self.include_specific_report_suites:
            body["include_specific_report_suites"] = self.include_specific_report_suites
        if self.metrics:
            body["metrics"] = self.metrics
        if self.segments:
            body["segments"] = self.segments
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AdobeAnalyticsOptionsAdobeAnalyticsCustomReportOptions:
        """Deserializes the AdobeAnalyticsOptionsAdobeAnalyticsCustomReportOptions from a dictionary."""
        return cls(
            calculated_metrics=d.get("calculated_metrics", None),
            dimensions=d.get("dimensions", None),
            include_all_report_suites=d.get("include_all_report_suites", None),
            include_specific_report_suites=d.get("include_specific_report_suites", None),
            metrics=d.get("metrics", None),
            segments=d.get("segments", None),
        )


@dataclass
class ApiSourceConnectorConfig:
    """Top-level configuration for API Source connectors with arbitrary configuration."""

    configs: Optional[Dict[str, str]] = None
    """Arbitrary key-value configuration values for the API Source connector."""

    def as_dict(self) -> dict:
        """Serializes the ApiSourceConnectorConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.configs:
            body["configs"] = self.configs
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ApiSourceConnectorConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.configs:
            body["configs"] = self.configs
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ApiSourceConnectorConfig:
        """Deserializes the ApiSourceConnectorConfig from a dictionary."""
        return cls(configs=d.get("configs", None))


@dataclass
class ApiSourceConnectorOptions:
    """Options for API Source connectors with arbitrary configuration."""

    options: Optional[Dict[str, str]] = None
    """Arbitrary key-value configuration options for the API Source connector."""

    def as_dict(self) -> dict:
        """Serializes the ApiSourceConnectorOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.options:
            body["options"] = self.options
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ApiSourceConnectorOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.options:
            body["options"] = self.options
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ApiSourceConnectorOptions:
        """Deserializes the ApiSourceConnectorOptions from a dictionary."""
        return cls(options=d.get("options", None))


@dataclass
class ApplyEnvironmentRequestResponse:
    def as_dict(self) -> dict:
        """Serializes the ApplyEnvironmentRequestResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ApplyEnvironmentRequestResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ApplyEnvironmentRequestResponse:
        """Deserializes the ApplyEnvironmentRequestResponse from a dictionary."""
        return cls()


@dataclass
class AutoFullRefreshPolicy:
    """Policy for auto full refresh."""

    enabled: bool
    """(Required, Mutable) Whether to enable auto full refresh or not."""

    min_interval_hours: Optional[int] = None
    """(Optional, Mutable) Specify the minimum interval in hours between the timestamp at which a table
    was last full refreshed and the current timestamp for triggering auto full If unspecified and
    autoFullRefresh is enabled then by default min_interval_hours is 24 hours."""

    def as_dict(self) -> dict:
        """Serializes the AutoFullRefreshPolicy into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.enabled is not None:
            body["enabled"] = self.enabled
        if self.min_interval_hours is not None:
            body["min_interval_hours"] = self.min_interval_hours
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AutoFullRefreshPolicy into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.enabled is not None:
            body["enabled"] = self.enabled
        if self.min_interval_hours is not None:
            body["min_interval_hours"] = self.min_interval_hours
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AutoFullRefreshPolicy:
        """Deserializes the AutoFullRefreshPolicy from a dictionary."""
        return cls(enabled=d.get("enabled", None), min_interval_hours=d.get("min_interval_hours", None))


@dataclass
class AvroTransformerOptions:
    parse_mode: Optional[ParseMode] = None
    """(Optional) Parse mode for Avro data. Valid values: FAILFAST, PERMISSIVE. Defaults to PERMISSIVE."""

    schema: Optional[str] = None
    """Inline Avro JSON schema string."""

    schema_file_path: Optional[str] = None
    """Path to a schema file (.avsc)."""

    schema_registry: Optional[SchemaRegistryConfig] = None
    """(Optional) Schema registry to resolve the Avro schema at runtime instead of providing it inline
    or via a file path."""

    def as_dict(self) -> dict:
        """Serializes the AvroTransformerOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.parse_mode is not None:
            body["parse_mode"] = self.parse_mode.value
        if self.schema is not None:
            body["schema"] = self.schema
        if self.schema_file_path is not None:
            body["schema_file_path"] = self.schema_file_path
        if self.schema_registry:
            body["schema_registry"] = self.schema_registry.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AvroTransformerOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.parse_mode is not None:
            body["parse_mode"] = self.parse_mode
        if self.schema is not None:
            body["schema"] = self.schema
        if self.schema_file_path is not None:
            body["schema_file_path"] = self.schema_file_path
        if self.schema_registry:
            body["schema_registry"] = self.schema_registry
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AvroTransformerOptions:
        """Deserializes the AvroTransformerOptions from a dictionary."""
        return cls(
            parse_mode=_enum(d, "parse_mode", ParseMode),
            schema=d.get("schema", None),
            schema_file_path=d.get("schema_file_path", None),
            schema_registry=_from_dict(d, "schema_registry", SchemaRegistryConfig),
        )


class CloneMode(Enum):
    """Enum to specify which mode of clone to execute"""

    MIGRATE_TO_UC = "MIGRATE_TO_UC"


@dataclass
class ClonePipelineResponse:
    pipeline_id: Optional[str] = None
    """The pipeline id of the cloned pipeline"""

    def as_dict(self) -> dict:
        """Serializes the ClonePipelineResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ClonePipelineResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ClonePipelineResponse:
        """Deserializes the ClonePipelineResponse from a dictionary."""
        return cls(pipeline_id=d.get("pipeline_id", None))


@dataclass
class ConfluenceConnectorOptions:
    """Confluence specific options for ingestion"""

    include_confluence_spaces: Optional[List[str]] = None
    """(Optional) Spaces to filter Confluence data on"""

    def as_dict(self) -> dict:
        """Serializes the ConfluenceConnectorOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.include_confluence_spaces:
            body["include_confluence_spaces"] = [v for v in self.include_confluence_spaces]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ConfluenceConnectorOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.include_confluence_spaces:
            body["include_confluence_spaces"] = self.include_confluence_spaces
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ConfluenceConnectorOptions:
        """Deserializes the ConfluenceConnectorOptions from a dictionary."""
        return cls(include_confluence_spaces=d.get("include_confluence_spaces", None))


@dataclass
class ConfluentSchemaRegistryOptions:
    subject: Optional[str] = None
    """Required: subject name to resolve in the registry."""

    def as_dict(self) -> dict:
        """Serializes the ConfluentSchemaRegistryOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.subject is not None:
            body["subject"] = self.subject
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ConfluentSchemaRegistryOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.subject is not None:
            body["subject"] = self.subject
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ConfluentSchemaRegistryOptions:
        """Deserializes the ConfluentSchemaRegistryOptions from a dictionary."""
        return cls(subject=d.get("subject", None))


@dataclass
class ConnectionParameters:
    source_catalog: Optional[str] = None
    """Source catalog for initial connection. This is necessary for schema exploration in some database
    systems like Oracle, and optional but nice-to-have in some other database systems like Postgres.
    For Oracle databases, this maps to a service name."""

    def as_dict(self) -> dict:
        """Serializes the ConnectionParameters into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.source_catalog is not None:
            body["source_catalog"] = self.source_catalog
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ConnectionParameters into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.source_catalog is not None:
            body["source_catalog"] = self.source_catalog
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ConnectionParameters:
        """Deserializes the ConnectionParameters from a dictionary."""
        return cls(source_catalog=d.get("source_catalog", None))


@dataclass
class ConnectorOptions:
    """Wrapper message for source-specific options to support multiple connector types"""

    adobe_analytics_options: Optional[AdobeAnalyticsOptions] = None

    api_source_connector_options: Optional[ApiSourceConnectorOptions] = None
    """Connector-specific options for API Source connectors."""

    confluence_options: Optional[ConfluenceConnectorOptions] = None

    gdrive_options: Optional[GoogleDriveOptions] = None

    google_ads_options: Optional[GoogleAdsOptions] = None
    """Google Ads options for this object, such as the lookback window, sync start date and custom
    report definition."""

    jira_options: Optional[JiraConnectorOptions] = None

    kafka_options: Optional[KafkaOptions] = None

    linkedin_ads_options: Optional[LinkedInAdsOptions] = None

    marketo_options: Optional[MarketoOptions] = None

    meta_ads_options: Optional[MetaMarketingOptions] = None

    onedrive_options: Optional[OneDriveOptions] = None

    outlook_options: Optional[OutlookOptions] = None

    rabbitmq_options: Optional[RabbitmqOptions] = None

    reddit_ads_options: Optional[RedditAdsOptions] = None

    sharepoint_options: Optional[SharepointOptions] = None

    smartsheet_options: Optional[SmartsheetOptions] = None

    tiktok_ads_options: Optional[TikTokAdsOptions] = None
    """TikTok Ads options for this object, such as the lookback window, sync start date and custom
    report definition."""

    zendesk_support_options: Optional[ZendeskSupportOptions] = None

    def as_dict(self) -> dict:
        """Serializes the ConnectorOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.adobe_analytics_options:
            body["adobe_analytics_options"] = self.adobe_analytics_options.as_dict()
        if self.api_source_connector_options:
            body["api_source_connector_options"] = self.api_source_connector_options.as_dict()
        if self.confluence_options:
            body["confluence_options"] = self.confluence_options.as_dict()
        if self.gdrive_options:
            body["gdrive_options"] = self.gdrive_options.as_dict()
        if self.google_ads_options:
            body["google_ads_options"] = self.google_ads_options.as_dict()
        if self.jira_options:
            body["jira_options"] = self.jira_options.as_dict()
        if self.kafka_options:
            body["kafka_options"] = self.kafka_options.as_dict()
        if self.linkedin_ads_options:
            body["linkedin_ads_options"] = self.linkedin_ads_options.as_dict()
        if self.marketo_options:
            body["marketo_options"] = self.marketo_options.as_dict()
        if self.meta_ads_options:
            body["meta_ads_options"] = self.meta_ads_options.as_dict()
        if self.onedrive_options:
            body["onedrive_options"] = self.onedrive_options.as_dict()
        if self.outlook_options:
            body["outlook_options"] = self.outlook_options.as_dict()
        if self.rabbitmq_options:
            body["rabbitmq_options"] = self.rabbitmq_options.as_dict()
        if self.reddit_ads_options:
            body["reddit_ads_options"] = self.reddit_ads_options.as_dict()
        if self.sharepoint_options:
            body["sharepoint_options"] = self.sharepoint_options.as_dict()
        if self.smartsheet_options:
            body["smartsheet_options"] = self.smartsheet_options.as_dict()
        if self.tiktok_ads_options:
            body["tiktok_ads_options"] = self.tiktok_ads_options.as_dict()
        if self.zendesk_support_options:
            body["zendesk_support_options"] = self.zendesk_support_options.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ConnectorOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.adobe_analytics_options:
            body["adobe_analytics_options"] = self.adobe_analytics_options
        if self.api_source_connector_options:
            body["api_source_connector_options"] = self.api_source_connector_options
        if self.confluence_options:
            body["confluence_options"] = self.confluence_options
        if self.gdrive_options:
            body["gdrive_options"] = self.gdrive_options
        if self.google_ads_options:
            body["google_ads_options"] = self.google_ads_options
        if self.jira_options:
            body["jira_options"] = self.jira_options
        if self.kafka_options:
            body["kafka_options"] = self.kafka_options
        if self.linkedin_ads_options:
            body["linkedin_ads_options"] = self.linkedin_ads_options
        if self.marketo_options:
            body["marketo_options"] = self.marketo_options
        if self.meta_ads_options:
            body["meta_ads_options"] = self.meta_ads_options
        if self.onedrive_options:
            body["onedrive_options"] = self.onedrive_options
        if self.outlook_options:
            body["outlook_options"] = self.outlook_options
        if self.rabbitmq_options:
            body["rabbitmq_options"] = self.rabbitmq_options
        if self.reddit_ads_options:
            body["reddit_ads_options"] = self.reddit_ads_options
        if self.sharepoint_options:
            body["sharepoint_options"] = self.sharepoint_options
        if self.smartsheet_options:
            body["smartsheet_options"] = self.smartsheet_options
        if self.tiktok_ads_options:
            body["tiktok_ads_options"] = self.tiktok_ads_options
        if self.zendesk_support_options:
            body["zendesk_support_options"] = self.zendesk_support_options
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ConnectorOptions:
        """Deserializes the ConnectorOptions from a dictionary."""
        return cls(
            adobe_analytics_options=_from_dict(d, "adobe_analytics_options", AdobeAnalyticsOptions),
            api_source_connector_options=_from_dict(d, "api_source_connector_options", ApiSourceConnectorOptions),
            confluence_options=_from_dict(d, "confluence_options", ConfluenceConnectorOptions),
            gdrive_options=_from_dict(d, "gdrive_options", GoogleDriveOptions),
            google_ads_options=_from_dict(d, "google_ads_options", GoogleAdsOptions),
            jira_options=_from_dict(d, "jira_options", JiraConnectorOptions),
            kafka_options=_from_dict(d, "kafka_options", KafkaOptions),
            linkedin_ads_options=_from_dict(d, "linkedin_ads_options", LinkedInAdsOptions),
            marketo_options=_from_dict(d, "marketo_options", MarketoOptions),
            meta_ads_options=_from_dict(d, "meta_ads_options", MetaMarketingOptions),
            onedrive_options=_from_dict(d, "onedrive_options", OneDriveOptions),
            outlook_options=_from_dict(d, "outlook_options", OutlookOptions),
            rabbitmq_options=_from_dict(d, "rabbitmq_options", RabbitmqOptions),
            reddit_ads_options=_from_dict(d, "reddit_ads_options", RedditAdsOptions),
            sharepoint_options=_from_dict(d, "sharepoint_options", SharepointOptions),
            smartsheet_options=_from_dict(d, "smartsheet_options", SmartsheetOptions),
            tiktok_ads_options=_from_dict(d, "tiktok_ads_options", TikTokAdsOptions),
            zendesk_support_options=_from_dict(d, "zendesk_support_options", ZendeskSupportOptions),
        )


class ConnectorType(Enum):
    """For certain database sources LakeFlow Connect offers both query based and cdc ingestion,
    ConnectorType can bse used to convey the type of ingestion. If connection_name is provided for
    database sources, we default to Query Based ingestion"""

    CDC = "CDC"
    QUERY_BASED = "QUERY_BASED"


@dataclass
class CreatePipelineResponse:
    effective_settings: Optional[PipelineSpec] = None
    """Only returned when dry_run is true."""

    pipeline_id: Optional[str] = None
    """The unique identifier for the newly created pipeline. Only returned when dry_run is false."""

    def as_dict(self) -> dict:
        """Serializes the CreatePipelineResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.effective_settings:
            body["effective_settings"] = self.effective_settings.as_dict()
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreatePipelineResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.effective_settings:
            body["effective_settings"] = self.effective_settings
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreatePipelineResponse:
        """Deserializes the CreatePipelineResponse from a dictionary."""
        return cls(
            effective_settings=_from_dict(d, "effective_settings", PipelineSpec), pipeline_id=d.get("pipeline_id", None)
        )


@dataclass
class CronTrigger:
    quartz_cron_schedule: Optional[str] = None

    timezone_id: Optional[str] = None

    def as_dict(self) -> dict:
        """Serializes the CronTrigger into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.quartz_cron_schedule is not None:
            body["quartz_cron_schedule"] = self.quartz_cron_schedule
        if self.timezone_id is not None:
            body["timezone_id"] = self.timezone_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CronTrigger into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.quartz_cron_schedule is not None:
            body["quartz_cron_schedule"] = self.quartz_cron_schedule
        if self.timezone_id is not None:
            body["timezone_id"] = self.timezone_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CronTrigger:
        """Deserializes the CronTrigger from a dictionary."""
        return cls(quartz_cron_schedule=d.get("quartz_cron_schedule", None), timezone_id=d.get("timezone_id", None))


@dataclass
class DataPlaneId:
    instance: Optional[str] = None
    """The instance name of the data plane emitting an event."""

    seq_no: Optional[int] = None
    """A sequence number, unique and increasing within the data plane instance."""

    def as_dict(self) -> dict:
        """Serializes the DataPlaneId into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.instance is not None:
            body["instance"] = self.instance
        if self.seq_no is not None:
            body["seq_no"] = self.seq_no
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DataPlaneId into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.instance is not None:
            body["instance"] = self.instance
        if self.seq_no is not None:
            body["seq_no"] = self.seq_no
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DataPlaneId:
        """Deserializes the DataPlaneId from a dictionary."""
        return cls(instance=d.get("instance", None), seq_no=_int64(d, "seq_no"))


@dataclass
class DataStagingOptions:
    """Location of staged data storage"""

    catalog_name: str
    """(Required, Immutable) The name of the catalog for the connector's staging storage location."""

    schema_name: str
    """(Required, Immutable) The name of the schema for the connector's staging storage location."""

    volume_name: Optional[str] = None
    """(Optional) The Unity Catalog-compatible name for the storage location. This is the volume to use
    for the data that is extracted by the connector. Spark Declarative Pipelines system will
    automatically create the volume under the catalog and schema. For Combined Cdc Managed Ingestion
    pipelines default name for the volume would be :
    __databricks_ingestion_gateway_staging_data-$pipelineId"""

    def as_dict(self) -> dict:
        """Serializes the DataStagingOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.volume_name is not None:
            body["volume_name"] = self.volume_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DataStagingOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.volume_name is not None:
            body["volume_name"] = self.volume_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DataStagingOptions:
        """Deserializes the DataStagingOptions from a dictionary."""
        return cls(
            catalog_name=d.get("catalog_name", None),
            schema_name=d.get("schema_name", None),
            volume_name=d.get("volume_name", None),
        )


@dataclass
class Dataset:
    """A dataset defined by the pipeline."""

    dataset_type: Optional[DatasetType] = None
    """The type of the dataset. TABLE is deprecated and never returned."""

    input_flows: Optional[List[str]] = None
    """The flows that write to this dataset."""

    is_private: Optional[bool] = None
    """Whether the dataset is private to the pipeline, i.e. not published to the catalog."""

    def as_dict(self) -> dict:
        """Serializes the Dataset into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dataset_type is not None:
            body["dataset_type"] = self.dataset_type.value
        if self.input_flows:
            body["input_flows"] = [v for v in self.input_flows]
        if self.is_private is not None:
            body["is_private"] = self.is_private
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Dataset into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dataset_type is not None:
            body["dataset_type"] = self.dataset_type
        if self.input_flows:
            body["input_flows"] = self.input_flows
        if self.is_private is not None:
            body["is_private"] = self.is_private
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Dataset:
        """Deserializes the Dataset from a dictionary."""
        return cls(
            dataset_type=_enum(d, "dataset_type", DatasetType),
            input_flows=d.get("input_flows", None),
            is_private=d.get("is_private", None),
        )


class DatasetType(Enum):
    """The type of a pipeline dataset."""

    DATASET_TYPE_UNKNOWN = "DATASET_TYPE_UNKNOWN"
    MANAGED_TABLE = "MANAGED_TABLE"
    MATERIALIZED_VIEW = "MATERIALIZED_VIEW"
    STREAMING_TABLE = "STREAMING_TABLE"
    TABLE = "TABLE"
    VIEW = "VIEW"


class DayOfWeek(Enum):
    """Days of week in which the window is allowed to happen. If not specified all days of the week
    will be used."""

    FRIDAY = "FRIDAY"
    MONDAY = "MONDAY"
    SATURDAY = "SATURDAY"
    SUNDAY = "SUNDAY"
    THURSDAY = "THURSDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"


@dataclass
class DeletePipelineResponse:
    def as_dict(self) -> dict:
        """Serializes the DeletePipelineResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeletePipelineResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeletePipelineResponse:
        """Deserializes the DeletePipelineResponse from a dictionary."""
        return cls()


class DeploymentKind(Enum):
    """The deployment method that manages the pipeline:

    - BUNDLE: The pipeline is managed by a Databricks Asset Bundle."""

    BUNDLE = "BUNDLE"


@dataclass
class EditPipelineResponse:
    def as_dict(self) -> dict:
        """Serializes the EditPipelineResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EditPipelineResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EditPipelineResponse:
        """Deserializes the EditPipelineResponse from a dictionary."""
        return cls()


@dataclass
class ErrorDetail:
    exceptions: Optional[List[SerializedException]] = None
    """The exception thrown for this error, with its chain of cause."""

    fatal: Optional[bool] = None
    """Whether this error is considered fatal, that is, unrecoverable."""

    def as_dict(self) -> dict:
        """Serializes the ErrorDetail into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.exceptions:
            body["exceptions"] = [v.as_dict() for v in self.exceptions]
        if self.fatal is not None:
            body["fatal"] = self.fatal
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ErrorDetail into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.exceptions:
            body["exceptions"] = self.exceptions
        if self.fatal is not None:
            body["fatal"] = self.fatal
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ErrorDetail:
        """Deserializes the ErrorDetail from a dictionary."""
        return cls(exceptions=_repeated_dict(d, "exceptions", SerializedException), fatal=d.get("fatal", None))


class EventLevel(Enum):
    """The severity level of the event."""

    ERROR = "ERROR"
    INFO = "INFO"
    METRICS = "METRICS"
    WARN = "WARN"


@dataclass
class EventLogSpec:
    """Configurable event log parameters."""

    catalog: Optional[str] = None
    """The UC catalog the event log is published under."""

    name: Optional[str] = None
    """The name the event log is published to in UC."""

    schema: Optional[str] = None
    """The UC schema the event log is published under."""

    def as_dict(self) -> dict:
        """Serializes the EventLogSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.catalog is not None:
            body["catalog"] = self.catalog
        if self.name is not None:
            body["name"] = self.name
        if self.schema is not None:
            body["schema"] = self.schema
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EventLogSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.catalog is not None:
            body["catalog"] = self.catalog
        if self.name is not None:
            body["name"] = self.name
        if self.schema is not None:
            body["schema"] = self.schema
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EventLogSpec:
        """Deserializes the EventLogSpec from a dictionary."""
        return cls(catalog=d.get("catalog", None), name=d.get("name", None), schema=d.get("schema", None))


@dataclass
class FileFilter:
    modified_after: Optional[str] = None
    """Include files with modification times occurring after the specified time. Timestamp format:
    YYYY-MM-DDTHH:mm:ss (e.g. 2020-06-01T13:00:00) Based on
    https://spark.apache.org/docs/latest/sql-data-sources-generic-options.html#modification-time-path-filters"""

    modified_before: Optional[str] = None
    """Include files with modification times occurring before the specified time. Timestamp format:
    YYYY-MM-DDTHH:mm:ss (e.g. 2020-06-01T13:00:00) Based on
    https://spark.apache.org/docs/latest/sql-data-sources-generic-options.html#modification-time-path-filters"""

    path_filter: Optional[str] = None
    """Include files with file names matching the pattern Based on
    https://spark.apache.org/docs/latest/sql-data-sources-generic-options.html#path-glob-filter"""

    def as_dict(self) -> dict:
        """Serializes the FileFilter into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.modified_after is not None:
            body["modified_after"] = self.modified_after
        if self.modified_before is not None:
            body["modified_before"] = self.modified_before
        if self.path_filter is not None:
            body["path_filter"] = self.path_filter
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FileFilter into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.modified_after is not None:
            body["modified_after"] = self.modified_after
        if self.modified_before is not None:
            body["modified_before"] = self.modified_before
        if self.path_filter is not None:
            body["path_filter"] = self.path_filter
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FileFilter:
        """Deserializes the FileFilter from a dictionary."""
        return cls(
            modified_after=d.get("modified_after", None),
            modified_before=d.get("modified_before", None),
            path_filter=d.get("path_filter", None),
        )


@dataclass
class FileIngestionOptions:
    corrupt_record_column: Optional[str] = None

    file_filters: Optional[List[FileFilter]] = None
    """Generic options"""

    format: Optional[FileIngestionOptionsFileFormat] = None
    """required for TableSpec"""

    format_options: Optional[Dict[str, str]] = None
    """Format-specific options Based on
    https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/options#file-format-options"""

    ignore_corrupt_files: Optional[bool] = None

    infer_column_types: Optional[bool] = None

    reader_case_sensitive: Optional[bool] = None
    """Column name case sensitivity
    https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema#change-case-sensitive-behavior"""

    rescued_data_column: Optional[str] = None

    schema_evolution_mode: Optional[FileIngestionOptionsSchemaEvolutionMode] = None

    schema_hints: Optional[str] = None
    """Override inferred schema of specific columns Based on
    https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema#override-schema-inference-with-schema-hints"""

    single_variant_column: Optional[str] = None

    def as_dict(self) -> dict:
        """Serializes the FileIngestionOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.corrupt_record_column is not None:
            body["corrupt_record_column"] = self.corrupt_record_column
        if self.file_filters:
            body["file_filters"] = [v.as_dict() for v in self.file_filters]
        if self.format is not None:
            body["format"] = self.format.value
        if self.format_options:
            body["format_options"] = self.format_options
        if self.ignore_corrupt_files is not None:
            body["ignore_corrupt_files"] = self.ignore_corrupt_files
        if self.infer_column_types is not None:
            body["infer_column_types"] = self.infer_column_types
        if self.reader_case_sensitive is not None:
            body["reader_case_sensitive"] = self.reader_case_sensitive
        if self.rescued_data_column is not None:
            body["rescued_data_column"] = self.rescued_data_column
        if self.schema_evolution_mode is not None:
            body["schema_evolution_mode"] = self.schema_evolution_mode.value
        if self.schema_hints is not None:
            body["schema_hints"] = self.schema_hints
        if self.single_variant_column is not None:
            body["single_variant_column"] = self.single_variant_column
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FileIngestionOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.corrupt_record_column is not None:
            body["corrupt_record_column"] = self.corrupt_record_column
        if self.file_filters:
            body["file_filters"] = self.file_filters
        if self.format is not None:
            body["format"] = self.format
        if self.format_options:
            body["format_options"] = self.format_options
        if self.ignore_corrupt_files is not None:
            body["ignore_corrupt_files"] = self.ignore_corrupt_files
        if self.infer_column_types is not None:
            body["infer_column_types"] = self.infer_column_types
        if self.reader_case_sensitive is not None:
            body["reader_case_sensitive"] = self.reader_case_sensitive
        if self.rescued_data_column is not None:
            body["rescued_data_column"] = self.rescued_data_column
        if self.schema_evolution_mode is not None:
            body["schema_evolution_mode"] = self.schema_evolution_mode
        if self.schema_hints is not None:
            body["schema_hints"] = self.schema_hints
        if self.single_variant_column is not None:
            body["single_variant_column"] = self.single_variant_column
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FileIngestionOptions:
        """Deserializes the FileIngestionOptions from a dictionary."""
        return cls(
            corrupt_record_column=d.get("corrupt_record_column", None),
            file_filters=_repeated_dict(d, "file_filters", FileFilter),
            format=_enum(d, "format", FileIngestionOptionsFileFormat),
            format_options=d.get("format_options", None),
            ignore_corrupt_files=d.get("ignore_corrupt_files", None),
            infer_column_types=d.get("infer_column_types", None),
            reader_case_sensitive=d.get("reader_case_sensitive", None),
            rescued_data_column=d.get("rescued_data_column", None),
            schema_evolution_mode=_enum(d, "schema_evolution_mode", FileIngestionOptionsSchemaEvolutionMode),
            schema_hints=d.get("schema_hints", None),
            single_variant_column=d.get("single_variant_column", None),
        )


class FileIngestionOptionsFileFormat(Enum):
    AVRO = "AVRO"
    BINARYFILE = "BINARYFILE"
    CSV = "CSV"
    EXCEL = "EXCEL"
    JSON = "JSON"
    ORC = "ORC"
    PARQUET = "PARQUET"
    XML = "XML"


class FileIngestionOptionsSchemaEvolutionMode(Enum):
    """Based on
    https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema#how-does-auto-loader-schema-evolution-work"""

    ADD_NEW_COLUMNS = "ADD_NEW_COLUMNS"
    ADD_NEW_COLUMNS_WITH_TYPE_WIDENING = "ADD_NEW_COLUMNS_WITH_TYPE_WIDENING"
    FAIL_ON_NEW_COLUMNS = "FAIL_ON_NEW_COLUMNS"
    NONE = "NONE"
    RESCUE = "RESCUE"


@dataclass
class FileLibrary:
    path: Optional[str] = None
    """The absolute path of the source code."""

    def as_dict(self) -> dict:
        """Serializes the FileLibrary into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.path is not None:
            body["path"] = self.path
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FileLibrary into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.path is not None:
            body["path"] = self.path
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FileLibrary:
        """Deserializes the FileLibrary from a dictionary."""
        return cls(path=d.get("path", None))


@dataclass
class Filters:
    exclude: Optional[List[str]] = None
    """Paths to exclude."""

    include: Optional[List[str]] = None
    """Paths to include."""

    def as_dict(self) -> dict:
        """Serializes the Filters into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.exclude:
            body["exclude"] = [v for v in self.exclude]
        if self.include:
            body["include"] = [v for v in self.include]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Filters into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.exclude:
            body["exclude"] = self.exclude
        if self.include:
            body["include"] = self.include
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Filters:
        """Deserializes the Filters from a dictionary."""
        return cls(exclude=d.get("exclude", None), include=d.get("include", None))


@dataclass
class Flow:
    """A flow defined by the pipeline."""

    flow_type: Optional[FlowType] = None
    """The type of the flow. INCREMENTAL is deprecated and never returned."""

    input_datasets: Optional[List[str]] = None
    """The datasets of this pipeline this flow reads. Reads outside the pipeline are not represented."""

    output_dataset: Optional[str] = None
    """The dataset this flow writes."""

    output_sink: Optional[str] = None
    """The sink this flow writes."""

    def as_dict(self) -> dict:
        """Serializes the Flow into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.flow_type is not None:
            body["flow_type"] = self.flow_type.value
        if self.input_datasets:
            body["input_datasets"] = [v for v in self.input_datasets]
        if self.output_dataset is not None:
            body["output_dataset"] = self.output_dataset
        if self.output_sink is not None:
            body["output_sink"] = self.output_sink
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Flow into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.flow_type is not None:
            body["flow_type"] = self.flow_type
        if self.input_datasets:
            body["input_datasets"] = self.input_datasets
        if self.output_dataset is not None:
            body["output_dataset"] = self.output_dataset
        if self.output_sink is not None:
            body["output_sink"] = self.output_sink
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Flow:
        """Deserializes the Flow from a dictionary."""
        return cls(
            flow_type=_enum(d, "flow_type", FlowType),
            input_datasets=d.get("input_datasets", None),
            output_dataset=d.get("output_dataset", None),
            output_sink=d.get("output_sink", None),
        )


class FlowType(Enum):
    APPEND = "APPEND"
    CHANGE = "CHANGE"
    COMPLETE = "COMPLETE"
    INCREMENTAL = "INCREMENTAL"
    MATERIALIZED_VIEW = "MATERIALIZED_VIEW"
    REPLACE_WHERE = "REPLACE_WHERE"
    SNAPSHOT_CHANGE = "SNAPSHOT_CHANGE"
    UNKNOWN = "UNKNOWN"
    UPDATE = "UPDATE"
    VIEW = "VIEW"


@dataclass
class GetPipelinePermissionLevelsResponse:
    permission_levels: Optional[List[PipelinePermissionsDescription]] = None
    """Specific permission levels"""

    def as_dict(self) -> dict:
        """Serializes the GetPipelinePermissionLevelsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.permission_levels:
            body["permission_levels"] = [v.as_dict() for v in self.permission_levels]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetPipelinePermissionLevelsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.permission_levels:
            body["permission_levels"] = self.permission_levels
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetPipelinePermissionLevelsResponse:
        """Deserializes the GetPipelinePermissionLevelsResponse from a dictionary."""
        return cls(permission_levels=_repeated_dict(d, "permission_levels", PipelinePermissionsDescription))


@dataclass
class GetPipelineResponse:
    cause: Optional[str] = None
    """An optional message detailing the cause of the pipeline state."""

    cluster_id: Optional[str] = None
    """The ID of the cluster that the pipeline is running on."""

    creator_user_name: Optional[str] = None
    """The username of the pipeline creator."""

    effective_budget_policy_id: Optional[str] = None
    """Serverless budget policy ID of this pipeline."""

    effective_publishing_mode: Optional[PublishingMode] = None
    """Publishing mode of the pipeline"""

    effective_serverless_compute_id: Optional[str] = None
    """Serverless compute ID resolved for the pipeline. For the equivalent compute policy ID, use
    effective_compute_policy_id."""

    health: Optional[GetPipelineResponseHealth] = None
    """The health of a pipeline."""

    last_modified: Optional[int] = None
    """The last time the pipeline settings were modified or created."""

    latest_updates: Optional[List[UpdateStateInfo]] = None
    """Status of the latest updates for the pipeline. Ordered with the newest update first."""

    name: Optional[str] = None
    """A human friendly identifier for the pipeline, taken from the ``spec``."""

    parameters: Optional[Dict[str, str]] = None
    """Key/value map of default parameters to use for pipeline execution. Maximum total size: 10k
    characters (JSON format)"""

    pipeline_id: Optional[str] = None
    """The ID of the pipeline."""

    run_as: Optional[RunAs] = None
    """The user or service principal that the pipeline runs as, if specified in the request. This field
    indicates the explicit configuration of ``run_as`` for the pipeline. To find the value in all
    cases, explicit or implicit, use ``run_as_user_name``."""

    run_as_user_name: Optional[str] = None
    """Username of the user that the pipeline will run on behalf of."""

    spec: Optional[PipelineSpec] = None
    """The pipeline specification. This field is not returned when called by ``ListPipelines``."""

    state: Optional[PipelineState] = None
    """The pipeline state."""

    def as_dict(self) -> dict:
        """Serializes the GetPipelineResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.cause is not None:
            body["cause"] = self.cause
        if self.cluster_id is not None:
            body["cluster_id"] = self.cluster_id
        if self.creator_user_name is not None:
            body["creator_user_name"] = self.creator_user_name
        if self.effective_budget_policy_id is not None:
            body["effective_budget_policy_id"] = self.effective_budget_policy_id
        if self.effective_publishing_mode is not None:
            body["effective_publishing_mode"] = self.effective_publishing_mode.value
        if self.effective_serverless_compute_id is not None:
            body["effective_serverless_compute_id"] = self.effective_serverless_compute_id
        if self.health is not None:
            body["health"] = self.health.value
        if self.last_modified is not None:
            body["last_modified"] = self.last_modified
        if self.latest_updates:
            body["latest_updates"] = [v.as_dict() for v in self.latest_updates]
        if self.name is not None:
            body["name"] = self.name
        if self.parameters:
            body["parameters"] = self.parameters
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.run_as:
            body["run_as"] = self.run_as.as_dict()
        if self.run_as_user_name is not None:
            body["run_as_user_name"] = self.run_as_user_name
        if self.spec:
            body["spec"] = self.spec.as_dict()
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetPipelineResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.cause is not None:
            body["cause"] = self.cause
        if self.cluster_id is not None:
            body["cluster_id"] = self.cluster_id
        if self.creator_user_name is not None:
            body["creator_user_name"] = self.creator_user_name
        if self.effective_budget_policy_id is not None:
            body["effective_budget_policy_id"] = self.effective_budget_policy_id
        if self.effective_publishing_mode is not None:
            body["effective_publishing_mode"] = self.effective_publishing_mode
        if self.effective_serverless_compute_id is not None:
            body["effective_serverless_compute_id"] = self.effective_serverless_compute_id
        if self.health is not None:
            body["health"] = self.health
        if self.last_modified is not None:
            body["last_modified"] = self.last_modified
        if self.latest_updates:
            body["latest_updates"] = self.latest_updates
        if self.name is not None:
            body["name"] = self.name
        if self.parameters:
            body["parameters"] = self.parameters
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.run_as:
            body["run_as"] = self.run_as
        if self.run_as_user_name is not None:
            body["run_as_user_name"] = self.run_as_user_name
        if self.spec:
            body["spec"] = self.spec
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetPipelineResponse:
        """Deserializes the GetPipelineResponse from a dictionary."""
        return cls(
            cause=d.get("cause", None),
            cluster_id=d.get("cluster_id", None),
            creator_user_name=d.get("creator_user_name", None),
            effective_budget_policy_id=d.get("effective_budget_policy_id", None),
            effective_publishing_mode=_enum(d, "effective_publishing_mode", PublishingMode),
            effective_serverless_compute_id=d.get("effective_serverless_compute_id", None),
            health=_enum(d, "health", GetPipelineResponseHealth),
            last_modified=_int64(d, "last_modified"),
            latest_updates=_repeated_dict(d, "latest_updates", UpdateStateInfo),
            name=d.get("name", None),
            parameters=d.get("parameters", None),
            pipeline_id=d.get("pipeline_id", None),
            run_as=_from_dict(d, "run_as", RunAs),
            run_as_user_name=d.get("run_as_user_name", None),
            spec=_from_dict(d, "spec", PipelineSpec),
            state=_enum(d, "state", PipelineState),
        )


class GetPipelineResponseHealth(Enum):
    """The health of a pipeline."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"


@dataclass
class GetUpdateResponse:
    update: Optional[UpdateInfo] = None
    """The current update info."""

    def as_dict(self) -> dict:
        """Serializes the GetUpdateResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.update:
            body["update"] = self.update.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetUpdateResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.update:
            body["update"] = self.update
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetUpdateResponse:
        """Deserializes the GetUpdateResponse from a dictionary."""
        return cls(update=_from_dict(d, "update", UpdateInfo))


@dataclass
class GoogleAdsConfig:
    manager_account_id: Optional[str] = None
    """(Required) Manager Account ID (also called MCC Account ID) used to list and access customer
    accounts under this manager account. This is required for fetching the list of customer accounts
    during source selection. If the same field is also set in the object-level GoogleAdsOptions
    (connector_options), the object-level value takes precedence over this top-level config."""

    def as_dict(self) -> dict:
        """Serializes the GoogleAdsConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.manager_account_id is not None:
            body["manager_account_id"] = self.manager_account_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GoogleAdsConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.manager_account_id is not None:
            body["manager_account_id"] = self.manager_account_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GoogleAdsConfig:
        """Deserializes the GoogleAdsConfig from a dictionary."""
        return cls(manager_account_id=d.get("manager_account_id", None))


@dataclass
class GoogleAdsCustomReportOptions:
    """User-defined custom report for the Google Ads connector. Mirrors the resource + fields +
    segments + metrics model that Google Ads GAQL exposes. The customer account this report runs
    against is supplied by the source schema (namespace), not by this message. The whole message is
    gated by the parent GoogleAdsOptions.custom_report_options stage; per-field stage annotations
    are intentionally omitted. Only supported on table-type objects: a custom report requires a
    destination table, so it cannot be specified at the schema/source level."""

    resource: str
    """(Required) Google Ads resource to query (e.g. "ad_group_ad", "keyword_view",
    "search_term_view"). Must be a resource that has metrics. Values are validated against Google
    Ads' field-service catalog at pipeline plan time."""

    metrics: Optional[List[str]] = None
    """(Optional) Metric fields to select (e.g. "metrics.clicks", "metrics.cost_micros"). Multiple
    values are joined into the GAQL SELECT clause."""

    resource_fields: Optional[List[str]] = None
    """(Optional) Resource fields to select, in fully-qualified GAQL form (e.g. "ad_group_ad.ad.id",
    "ad_group_ad.status"). Multiple values are joined into the GAQL SELECT clause."""

    segments: Optional[List[str]] = None
    """(Optional) Segment fields to select (e.g. "segments.date", "segments.device"). Must include at
    least one of segments.date, segments.week, or segments.month — that segment is used as the
    incremental cursor for the table."""

    def as_dict(self) -> dict:
        """Serializes the GoogleAdsCustomReportOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metrics:
            body["metrics"] = [v for v in self.metrics]
        if self.resource is not None:
            body["resource"] = self.resource
        if self.resource_fields:
            body["resource_fields"] = [v for v in self.resource_fields]
        if self.segments:
            body["segments"] = [v for v in self.segments]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GoogleAdsCustomReportOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metrics:
            body["metrics"] = self.metrics
        if self.resource is not None:
            body["resource"] = self.resource
        if self.resource_fields:
            body["resource_fields"] = self.resource_fields
        if self.segments:
            body["segments"] = self.segments
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GoogleAdsCustomReportOptions:
        """Deserializes the GoogleAdsCustomReportOptions from a dictionary."""
        return cls(
            metrics=d.get("metrics", None),
            resource=d.get("resource", None),
            resource_fields=d.get("resource_fields", None),
            segments=d.get("segments", None),
        )


@dataclass
class GoogleAdsOptions:
    """Google Ads specific options for ingestion (object-level). When set, these values override the
    corresponding fields in GoogleAdsConfig (source_configurations)."""

    manager_account_id: str
    """(Optional at this level) Manager Account ID (also called MCC Account ID) used to list and access
    customer accounts under this manager account. Overrides GoogleAdsConfig.manager_account_id from
    source_configurations when set."""

    custom_report_options: Optional[GoogleAdsCustomReportOptions] = None
    """(Optional) Custom report definition. When set, the table is treated as a user-defined Google Ads
    custom report: the connector synthesizes a GAQL query from the resource, fields, segments, and
    metrics specified here. When unset, the table must match one of the connector's prebuilt
    sources."""

    lookback_window_days: Optional[int] = None
    """(Optional) Number of days to look back for report tables to capture late-arriving data. If not
    specified, defaults to 30 days."""

    sync_start_date: Optional[str] = None
    """(Optional) Start date for the initial sync of report tables in YYYY-MM-DD format. This
    determines the earliest date from which to sync historical data. If not specified, defaults to 2
    years of historical data."""

    def as_dict(self) -> dict:
        """Serializes the GoogleAdsOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.custom_report_options:
            body["custom_report_options"] = self.custom_report_options.as_dict()
        if self.lookback_window_days is not None:
            body["lookback_window_days"] = self.lookback_window_days
        if self.manager_account_id is not None:
            body["manager_account_id"] = self.manager_account_id
        if self.sync_start_date is not None:
            body["sync_start_date"] = self.sync_start_date
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GoogleAdsOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.custom_report_options:
            body["custom_report_options"] = self.custom_report_options
        if self.lookback_window_days is not None:
            body["lookback_window_days"] = self.lookback_window_days
        if self.manager_account_id is not None:
            body["manager_account_id"] = self.manager_account_id
        if self.sync_start_date is not None:
            body["sync_start_date"] = self.sync_start_date
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GoogleAdsOptions:
        """Deserializes the GoogleAdsOptions from a dictionary."""
        return cls(
            custom_report_options=_from_dict(d, "custom_report_options", GoogleAdsCustomReportOptions),
            lookback_window_days=d.get("lookback_window_days", None),
            manager_account_id=d.get("manager_account_id", None),
            sync_start_date=d.get("sync_start_date", None),
        )


@dataclass
class GoogleDriveOptions:
    entity_type: Optional[GoogleDriveOptionsGoogleDriveEntityType] = None

    file_ingestion_options: Optional[FileIngestionOptions] = None

    url: Optional[str] = None
    """Google Drive URL."""

    def as_dict(self) -> dict:
        """Serializes the GoogleDriveOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.entity_type is not None:
            body["entity_type"] = self.entity_type.value
        if self.file_ingestion_options:
            body["file_ingestion_options"] = self.file_ingestion_options.as_dict()
        if self.url is not None:
            body["url"] = self.url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GoogleDriveOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.entity_type is not None:
            body["entity_type"] = self.entity_type
        if self.file_ingestion_options:
            body["file_ingestion_options"] = self.file_ingestion_options
        if self.url is not None:
            body["url"] = self.url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GoogleDriveOptions:
        """Deserializes the GoogleDriveOptions from a dictionary."""
        return cls(
            entity_type=_enum(d, "entity_type", GoogleDriveOptionsGoogleDriveEntityType),
            file_ingestion_options=_from_dict(d, "file_ingestion_options", FileIngestionOptions),
            url=d.get("url", None),
        )


class GoogleDriveOptionsGoogleDriveEntityType(Enum):
    FILE = "FILE"
    FILE_METADATA = "FILE_METADATA"
    PERMISSION = "PERMISSION"


@dataclass
class GraphElement:
    """One element of a pipeline update's graph: a dataset, sink or flow."""

    dataset: Optional[Dataset] = None
    """Set when the element is a dataset defined by the pipeline; see Dataset.dataset_type."""

    flow: Optional[Flow] = None
    """Set when the element is a flow: a query that reads data and writes to one dataset or sink. Every
    flow is returned as an element, including the flow that defines a materialized view or view."""

    identifier: Optional[str] = None
    """Always set. Fully qualified and unquoted, e.g. ``main.sales.orders``, when the pipeline
    qualifies the element. Unique among elements of the same kind."""

    sink: Optional[Sink] = None
    """Set when the element is a sink: an external destination written by the pipeline, such as a Kafka
    topic or Delta table."""

    def as_dict(self) -> dict:
        """Serializes the GraphElement into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dataset:
            body["dataset"] = self.dataset.as_dict()
        if self.flow:
            body["flow"] = self.flow.as_dict()
        if self.identifier is not None:
            body["identifier"] = self.identifier
        if self.sink:
            body["sink"] = self.sink.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GraphElement into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dataset:
            body["dataset"] = self.dataset
        if self.flow:
            body["flow"] = self.flow
        if self.identifier is not None:
            body["identifier"] = self.identifier
        if self.sink:
            body["sink"] = self.sink
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GraphElement:
        """Deserializes the GraphElement from a dictionary."""
        return cls(
            dataset=_from_dict(d, "dataset", Dataset),
            flow=_from_dict(d, "flow", Flow),
            identifier=d.get("identifier", None),
            sink=_from_dict(d, "sink", Sink),
        )


@dataclass
class IngestionConfig:
    report: Optional[ReportSpec] = None
    """Select a specific source report."""

    schema: Optional[SchemaSpec] = None
    """Select all tables from a specific source schema."""

    table: Optional[TableSpec] = None
    """Select a specific source table."""

    def as_dict(self) -> dict:
        """Serializes the IngestionConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.report:
            body["report"] = self.report.as_dict()
        if self.schema:
            body["schema"] = self.schema.as_dict()
        if self.table:
            body["table"] = self.table.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IngestionConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.report:
            body["report"] = self.report
        if self.schema:
            body["schema"] = self.schema
        if self.table:
            body["table"] = self.table
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IngestionConfig:
        """Deserializes the IngestionConfig from a dictionary."""
        return cls(
            report=_from_dict(d, "report", ReportSpec),
            schema=_from_dict(d, "schema", SchemaSpec),
            table=_from_dict(d, "table", TableSpec),
        )


@dataclass
class IngestionGatewayPipelineDefinition:
    connection_name: str
    """Immutable. The Unity Catalog connection that this gateway pipeline uses to communicate with the
    source."""

    gateway_storage_catalog: str
    """Required, Immutable. The name of the catalog for the gateway pipeline's storage location."""

    gateway_storage_schema: str
    """Required, Immutable. The name of the schema for the gateway pipelines's storage location."""

    connection_id: Optional[str] = None
    """[Deprecated, use connection_name instead] Immutable. The Unity Catalog connection that this
    gateway pipeline uses to communicate with the source."""

    connection_parameters: Optional[ConnectionParameters] = None
    """Optional, Internal. Parameters required to establish an initial connection with the source."""

    gateway_storage_name: Optional[str] = None
    """Optional. The Unity Catalog-compatible name for the gateway storage location. This is the
    destination to use for the data that is extracted by the gateway. Spark Declarative Pipelines
    system will automatically create the storage location under the catalog and schema."""

    def as_dict(self) -> dict:
        """Serializes the IngestionGatewayPipelineDefinition into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.connection_id is not None:
            body["connection_id"] = self.connection_id
        if self.connection_name is not None:
            body["connection_name"] = self.connection_name
        if self.connection_parameters:
            body["connection_parameters"] = self.connection_parameters.as_dict()
        if self.gateway_storage_catalog is not None:
            body["gateway_storage_catalog"] = self.gateway_storage_catalog
        if self.gateway_storage_name is not None:
            body["gateway_storage_name"] = self.gateway_storage_name
        if self.gateway_storage_schema is not None:
            body["gateway_storage_schema"] = self.gateway_storage_schema
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IngestionGatewayPipelineDefinition into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.connection_id is not None:
            body["connection_id"] = self.connection_id
        if self.connection_name is not None:
            body["connection_name"] = self.connection_name
        if self.connection_parameters:
            body["connection_parameters"] = self.connection_parameters
        if self.gateway_storage_catalog is not None:
            body["gateway_storage_catalog"] = self.gateway_storage_catalog
        if self.gateway_storage_name is not None:
            body["gateway_storage_name"] = self.gateway_storage_name
        if self.gateway_storage_schema is not None:
            body["gateway_storage_schema"] = self.gateway_storage_schema
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IngestionGatewayPipelineDefinition:
        """Deserializes the IngestionGatewayPipelineDefinition from a dictionary."""
        return cls(
            connection_id=d.get("connection_id", None),
            connection_name=d.get("connection_name", None),
            connection_parameters=_from_dict(d, "connection_parameters", ConnectionParameters),
            gateway_storage_catalog=d.get("gateway_storage_catalog", None),
            gateway_storage_name=d.get("gateway_storage_name", None),
            gateway_storage_schema=d.get("gateway_storage_schema", None),
        )


@dataclass
class IngestionPipelineDefinition:
    connection_name: Optional[str] = None
    """The Unity Catalog connection that this ingestion pipeline uses to communicate with the source.
    This is used with both connectors for applications like Salesforce, Workday, and so on, and also
    database connectors like Oracle, (connector_type = QUERY_BASED OR connector_type = CDC). If
    connection name corresponds to database connectors like Oracle, and connector_type is not
    provided then connector_type defaults to QUERY_BASED. If connector_type is passed as CDC we use
    Combined Cdc Managed Ingestion pipeline. Under certain conditions, this can be replaced with
    ingestion_gateway_id to change the connector to Cdc Managed Ingestion Pipeline with Gateway
    pipeline."""

    connector_type: Optional[ConnectorType] = None
    """(Optional) Connector Type for sources. Ex: CDC, Query Based."""

    data_staging_options: Optional[DataStagingOptions] = None
    """(Optional) Location of staged data storage. This is required for migration from Cdc Managed
    Ingestion Pipeline with Gateway pipeline to Combined Cdc Managed Ingestion Pipeline. If not
    specified, the volume for staged data will be created in catalog and schema/target specified in
    the top level pipeline definition."""

    full_refresh_window: Optional[OperationTimeWindow] = None
    """(Optional) A window that specifies a set of time ranges for snapshot queries in CDC."""

    ingest_from_uc_foreign_catalog: Optional[bool] = None
    """Immutable. If set to true, the pipeline will ingest tables from the UC foreign catalogs directly
    without the need to specify a UC connection or ingestion gateway. The ``source_catalog`` fields
    in objects of IngestionConfig are interpreted as the UC foreign catalogs to ingest from."""

    ingestion_gateway_id: Optional[str] = None
    """Identifier for the gateway that is used by this ingestion pipeline to communicate with the
    source database. This is used with CDC connectors to databases like SQL Server using a gateway
    pipeline (connector_type = CDC). Under certain conditions, this can be replaced with
    connection_name to change the connector to Combined Cdc Managed Ingestion Pipeline."""

    netsuite_jar_path: Optional[str] = None
    """Netsuite only configuration. When the field is set for a netsuite connector, the jar stored in
    the field will be validated and added to the classpath of pipeline's cluster."""

    objects: Optional[List[IngestionConfig]] = None
    """Required. Settings specifying tables to replicate and the destination for the replicated tables."""

    source_configurations: Optional[List[SourceConfig]] = None
    """Top-level source configurations"""

    source_type: Optional[IngestionSourceType] = None
    """The type of the foreign source. The source type will be inferred from the source connection or
    ingestion gateway. This field is output only and will be ignored if provided."""

    table_configuration: Optional[TableSpecificConfig] = None
    """Configuration settings to control the ingestion of tables. These settings are applied to all
    tables in the pipeline."""

    def as_dict(self) -> dict:
        """Serializes the IngestionPipelineDefinition into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.connection_name is not None:
            body["connection_name"] = self.connection_name
        if self.connector_type is not None:
            body["connector_type"] = self.connector_type.value
        if self.data_staging_options:
            body["data_staging_options"] = self.data_staging_options.as_dict()
        if self.full_refresh_window:
            body["full_refresh_window"] = self.full_refresh_window.as_dict()
        if self.ingest_from_uc_foreign_catalog is not None:
            body["ingest_from_uc_foreign_catalog"] = self.ingest_from_uc_foreign_catalog
        if self.ingestion_gateway_id is not None:
            body["ingestion_gateway_id"] = self.ingestion_gateway_id
        if self.netsuite_jar_path is not None:
            body["netsuite_jar_path"] = self.netsuite_jar_path
        if self.objects:
            body["objects"] = [v.as_dict() for v in self.objects]
        if self.source_configurations:
            body["source_configurations"] = [v.as_dict() for v in self.source_configurations]
        if self.source_type is not None:
            body["source_type"] = self.source_type.value
        if self.table_configuration:
            body["table_configuration"] = self.table_configuration.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IngestionPipelineDefinition into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.connection_name is not None:
            body["connection_name"] = self.connection_name
        if self.connector_type is not None:
            body["connector_type"] = self.connector_type
        if self.data_staging_options:
            body["data_staging_options"] = self.data_staging_options
        if self.full_refresh_window:
            body["full_refresh_window"] = self.full_refresh_window
        if self.ingest_from_uc_foreign_catalog is not None:
            body["ingest_from_uc_foreign_catalog"] = self.ingest_from_uc_foreign_catalog
        if self.ingestion_gateway_id is not None:
            body["ingestion_gateway_id"] = self.ingestion_gateway_id
        if self.netsuite_jar_path is not None:
            body["netsuite_jar_path"] = self.netsuite_jar_path
        if self.objects:
            body["objects"] = self.objects
        if self.source_configurations:
            body["source_configurations"] = self.source_configurations
        if self.source_type is not None:
            body["source_type"] = self.source_type
        if self.table_configuration:
            body["table_configuration"] = self.table_configuration
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IngestionPipelineDefinition:
        """Deserializes the IngestionPipelineDefinition from a dictionary."""
        return cls(
            connection_name=d.get("connection_name", None),
            connector_type=_enum(d, "connector_type", ConnectorType),
            data_staging_options=_from_dict(d, "data_staging_options", DataStagingOptions),
            full_refresh_window=_from_dict(d, "full_refresh_window", OperationTimeWindow),
            ingest_from_uc_foreign_catalog=d.get("ingest_from_uc_foreign_catalog", None),
            ingestion_gateway_id=d.get("ingestion_gateway_id", None),
            netsuite_jar_path=d.get("netsuite_jar_path", None),
            objects=_repeated_dict(d, "objects", IngestionConfig),
            source_configurations=_repeated_dict(d, "source_configurations", SourceConfig),
            source_type=_enum(d, "source_type", IngestionSourceType),
            table_configuration=_from_dict(d, "table_configuration", TableSpecificConfig),
        )


@dataclass
class IngestionPipelineDefinitionFanoutOptions:
    """Fanout configuration for multi-table routing from streaming sources. Routes each input record to
    a destination table based on a routing key derived from the record. The key value becomes the
    table name suffix: {destination_catalog}.{destination_schema}.{key_value}."""

    fanout_by: Optional[str] = None
    """Column path or SQL expression whose value determines the destination table. Supports dotted
    paths (e.g. "value.event_name") and expressions (e.g. "value:event_name::string")."""

    transforms: Optional[List[Transformer]] = None
    """Optional transforms applied to each route's DataFrame before writing to the destination table."""

    def as_dict(self) -> dict:
        """Serializes the IngestionPipelineDefinitionFanoutOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.fanout_by is not None:
            body["fanout_by"] = self.fanout_by
        if self.transforms:
            body["transforms"] = [v.as_dict() for v in self.transforms]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IngestionPipelineDefinitionFanoutOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.fanout_by is not None:
            body["fanout_by"] = self.fanout_by
        if self.transforms:
            body["transforms"] = self.transforms
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IngestionPipelineDefinitionFanoutOptions:
        """Deserializes the IngestionPipelineDefinitionFanoutOptions from a dictionary."""
        return cls(fanout_by=d.get("fanout_by", None), transforms=_repeated_dict(d, "transforms", Transformer))


@dataclass
class IngestionPipelineDefinitionTableSpecificConfigQueryBasedConnectorConfig:
    """Configurations that are only applicable for query-based ingestion connectors."""

    cursor_columns: Optional[List[str]] = None
    """The names of the monotonically increasing columns in the source table that are used to enable
    the table to be read and ingested incrementally through structured streaming. The columns are
    allowed to have repeated values but have to be non-decreasing. If the source data is merged into
    the destination (e.g., using SCD Type 1 or Type 2), these columns will implicitly define the
    ``sequence_by`` behavior. You can still explicitly set ``sequence_by`` to override this default."""

    deletion_condition: Optional[str] = None
    """Specifies a SQL WHERE condition that specifies that the source row has been deleted. This is
    sometimes referred to as "soft-deletes". For example: "Operation = 'DELETE'" or "is_deleted =
    true". This field is orthogonal to ``hard_deletion_sync_interval_in_seconds``, one for
    soft-deletes and the other for hard-deletes. See also the
    hard_deletion_sync_min_interval_in_seconds field for handling of "hard deletes" where the source
    rows are physically removed from the table."""

    hard_deletion_sync_min_interval_in_seconds: Optional[int] = None
    """Specifies the minimum interval (in seconds) between snapshots on primary keys for detecting and
    synchronizing hard deletions—i.e., rows that have been physically removed from the source
    table. This interval acts as a lower bound. If ingestion runs less frequently than this value,
    hard deletion synchronization will align with the actual ingestion frequency instead of
    happening more often. If not set, hard deletion synchronization via snapshots is disabled. This
    field is mutable and can be updated without triggering a full snapshot."""

    def as_dict(self) -> dict:
        """Serializes the IngestionPipelineDefinitionTableSpecificConfigQueryBasedConnectorConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.cursor_columns:
            body["cursor_columns"] = [v for v in self.cursor_columns]
        if self.deletion_condition is not None:
            body["deletion_condition"] = self.deletion_condition
        if self.hard_deletion_sync_min_interval_in_seconds is not None:
            body["hard_deletion_sync_min_interval_in_seconds"] = self.hard_deletion_sync_min_interval_in_seconds
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IngestionPipelineDefinitionTableSpecificConfigQueryBasedConnectorConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.cursor_columns:
            body["cursor_columns"] = self.cursor_columns
        if self.deletion_condition is not None:
            body["deletion_condition"] = self.deletion_condition
        if self.hard_deletion_sync_min_interval_in_seconds is not None:
            body["hard_deletion_sync_min_interval_in_seconds"] = self.hard_deletion_sync_min_interval_in_seconds
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IngestionPipelineDefinitionTableSpecificConfigQueryBasedConnectorConfig:
        """Deserializes the IngestionPipelineDefinitionTableSpecificConfigQueryBasedConnectorConfig from a dictionary."""
        return cls(
            cursor_columns=d.get("cursor_columns", None),
            deletion_condition=d.get("deletion_condition", None),
            hard_deletion_sync_min_interval_in_seconds=_int64(d, "hard_deletion_sync_min_interval_in_seconds"),
        )


@dataclass
class IngestionPipelineDefinitionWorkdayReportParameters:
    incremental: Optional[bool] = None
    """(Optional) Marks the report as incremental. This field is deprecated and should not be used. Use
    ``parameters`` instead. The incremental behavior is now controlled by the ``parameters`` field."""

    parameters: Optional[Dict[str, str]] = None
    """Parameters for the Workday report. Each key represents the parameter name (e.g., "start_date",
    "end_date"), and the corresponding value is a SQL-like expression used to compute the parameter
    value at runtime. Example: { "start_date": "{ coalesce(current_offset(), date(\"2025-02-01\"))
    }", "end_date": "{ current_date() - INTERVAL 1 DAY }" }"""

    report_parameters: Optional[List[IngestionPipelineDefinitionWorkdayReportParametersQueryKeyValue]] = None
    """(Optional) Additional custom parameters for Workday Report This field is deprecated and should
    not be used. Use ``parameters`` instead."""

    def as_dict(self) -> dict:
        """Serializes the IngestionPipelineDefinitionWorkdayReportParameters into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.incremental is not None:
            body["incremental"] = self.incremental
        if self.parameters:
            body["parameters"] = self.parameters
        if self.report_parameters:
            body["report_parameters"] = [v.as_dict() for v in self.report_parameters]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IngestionPipelineDefinitionWorkdayReportParameters into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.incremental is not None:
            body["incremental"] = self.incremental
        if self.parameters:
            body["parameters"] = self.parameters
        if self.report_parameters:
            body["report_parameters"] = self.report_parameters
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IngestionPipelineDefinitionWorkdayReportParameters:
        """Deserializes the IngestionPipelineDefinitionWorkdayReportParameters from a dictionary."""
        return cls(
            incremental=d.get("incremental", None),
            parameters=d.get("parameters", None),
            report_parameters=_repeated_dict(
                d, "report_parameters", IngestionPipelineDefinitionWorkdayReportParametersQueryKeyValue
            ),
        )


@dataclass
class IngestionPipelineDefinitionWorkdayReportParametersQueryKeyValue:
    key: Optional[str] = None
    """Key for the report parameter, can be a column name or other metadata"""

    value: Optional[str] = None
    """Value for the report parameter. Possible values it can take are these sql functions:
    
    1. coalesce(current_offset(), date("YYYY-MM-DD")) -> if current_offset() is null, then the
       passed date, else current_offset()
    2. current_date()
    3. date_sub(current_date(), x) -> subtract x (some non-negative integer) days from current date"""

    def as_dict(self) -> dict:
        """Serializes the IngestionPipelineDefinitionWorkdayReportParametersQueryKeyValue into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IngestionPipelineDefinitionWorkdayReportParametersQueryKeyValue into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IngestionPipelineDefinitionWorkdayReportParametersQueryKeyValue:
        """Deserializes the IngestionPipelineDefinitionWorkdayReportParametersQueryKeyValue from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


class IngestionSourceType(Enum):
    """Type of source system that a managed ingestion pipeline reads from."""

    ADOBE_ANALYTICS = "ADOBE_ANALYTICS"
    BIGQUERY = "BIGQUERY"
    CONFLUENCE = "CONFLUENCE"
    DYNAMICS365 = "DYNAMICS365"
    FOREIGN_CATALOG = "FOREIGN_CATALOG"
    GA4_RAW_DATA = "GA4_RAW_DATA"
    GOOGLE_ADS = "GOOGLE_ADS"
    GOOGLE_DRIVE = "GOOGLE_DRIVE"
    JIRA = "JIRA"
    MANAGED_POSTGRESQL = "MANAGED_POSTGRESQL"
    META_MARKETING = "META_MARKETING"
    MYSQL = "MYSQL"
    NETSUITE = "NETSUITE"
    ONEDRIVE = "ONEDRIVE"
    ORACLE = "ORACLE"
    OUTLOOK = "OUTLOOK"
    POSTGRESQL = "POSTGRESQL"
    RABBITMQ = "RABBITMQ"
    SALESFORCE = "SALESFORCE"
    SERVICENOW = "SERVICENOW"
    SHAREPOINT = "SHAREPOINT"
    SMARTSHEET = "SMARTSHEET"
    SQLSERVER = "SQLSERVER"
    TERADATA = "TERADATA"
    TIKTOK_ADS = "TIKTOK_ADS"
    WORKDAY_RAAS = "WORKDAY_RAAS"
    ZENDESK = "ZENDESK"


@dataclass
class JiraConnectorOptions:
    """Jira specific options for ingestion"""

    include_jira_spaces: Optional[List[str]] = None
    """(Optional) Projects to filter Jira data on"""

    def as_dict(self) -> dict:
        """Serializes the JiraConnectorOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.include_jira_spaces:
            body["include_jira_spaces"] = [v for v in self.include_jira_spaces]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the JiraConnectorOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.include_jira_spaces:
            body["include_jira_spaces"] = self.include_jira_spaces
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> JiraConnectorOptions:
        """Deserializes the JiraConnectorOptions from a dictionary."""
        return cls(include_jira_spaces=d.get("include_jira_spaces", None))


@dataclass
class JsonTransformerOptions:
    as_variant: Optional[bool] = None
    """Parse the entire value as a single Variant column."""

    schema: Optional[str] = None
    """Inline schema string for JSON parsing (Spark DDL format)."""

    schema_evolution_mode: Optional[FileIngestionOptionsSchemaEvolutionMode] = None
    """(Optional) Schema evolution mode for schema inference."""

    schema_file_path: Optional[str] = None
    """Path to a schema file (.ddl)."""

    schema_hints: Optional[str] = None
    """(Optional) Schema hints as a comma-separated string of "column_name type" pairs."""

    def as_dict(self) -> dict:
        """Serializes the JsonTransformerOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.as_variant is not None:
            body["as_variant"] = self.as_variant
        if self.schema is not None:
            body["schema"] = self.schema
        if self.schema_evolution_mode is not None:
            body["schema_evolution_mode"] = self.schema_evolution_mode.value
        if self.schema_file_path is not None:
            body["schema_file_path"] = self.schema_file_path
        if self.schema_hints is not None:
            body["schema_hints"] = self.schema_hints
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the JsonTransformerOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.as_variant is not None:
            body["as_variant"] = self.as_variant
        if self.schema is not None:
            body["schema"] = self.schema
        if self.schema_evolution_mode is not None:
            body["schema_evolution_mode"] = self.schema_evolution_mode
        if self.schema_file_path is not None:
            body["schema_file_path"] = self.schema_file_path
        if self.schema_hints is not None:
            body["schema_hints"] = self.schema_hints
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> JsonTransformerOptions:
        """Deserializes the JsonTransformerOptions from a dictionary."""
        return cls(
            as_variant=d.get("as_variant", None),
            schema=d.get("schema", None),
            schema_evolution_mode=_enum(d, "schema_evolution_mode", FileIngestionOptionsSchemaEvolutionMode),
            schema_file_path=d.get("schema_file_path", None),
            schema_hints=d.get("schema_hints", None),
        )


@dataclass
class KafkaOptions:
    client_config: Optional[Dict[str, str]] = None
    """Undocumented backdoor mechanism for overriding parameters to pass to the Kafka client. This is
    not supported and may break at any time."""

    key_transformer: Optional[Transformer] = None
    """(Optional) Transformer for the message key. If not specified, the key is left as raw bytes."""

    max_offsets_per_trigger: Optional[int] = None
    """Internal option to control the maximum number of offsets to process per trigger."""

    starting_offset: Optional[str] = None
    """(Optional) Where to begin reading when no checkpoint exists. Valid values: "latest" and
    "earliest". Defaults to "latest"."""

    topic_pattern: Optional[str] = None
    """Java regex pattern to subscribe to matching topics. Only one of topics or topic_pattern must be
    specified."""

    topics: Optional[List[str]] = None
    """Topics to subscribe to. Only one of topics or topic_pattern must be specified."""

    value_transformer: Optional[Transformer] = None
    """(Optional) Transformer for the message value. If not specified, the value is left as raw bytes."""

    def as_dict(self) -> dict:
        """Serializes the KafkaOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.client_config:
            body["client_config"] = self.client_config
        if self.key_transformer:
            body["key_transformer"] = self.key_transformer.as_dict()
        if self.max_offsets_per_trigger is not None:
            body["max_offsets_per_trigger"] = self.max_offsets_per_trigger
        if self.starting_offset is not None:
            body["starting_offset"] = self.starting_offset
        if self.topic_pattern is not None:
            body["topic_pattern"] = self.topic_pattern
        if self.topics:
            body["topics"] = [v for v in self.topics]
        if self.value_transformer:
            body["value_transformer"] = self.value_transformer.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the KafkaOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.client_config:
            body["client_config"] = self.client_config
        if self.key_transformer:
            body["key_transformer"] = self.key_transformer
        if self.max_offsets_per_trigger is not None:
            body["max_offsets_per_trigger"] = self.max_offsets_per_trigger
        if self.starting_offset is not None:
            body["starting_offset"] = self.starting_offset
        if self.topic_pattern is not None:
            body["topic_pattern"] = self.topic_pattern
        if self.topics:
            body["topics"] = self.topics
        if self.value_transformer:
            body["value_transformer"] = self.value_transformer
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> KafkaOptions:
        """Deserializes the KafkaOptions from a dictionary."""
        return cls(
            client_config=d.get("client_config", None),
            key_transformer=_from_dict(d, "key_transformer", Transformer),
            max_offsets_per_trigger=_int64(d, "max_offsets_per_trigger"),
            starting_offset=d.get("starting_offset", None),
            topic_pattern=d.get("topic_pattern", None),
            topics=d.get("topics", None),
            value_transformer=_from_dict(d, "value_transformer", Transformer),
        )


@dataclass
class LinkedInAdsOptions:
    """LinkedIn Ads specific options for ingestion. sync_start_date and lookback_window_days apply to
    both the prebuilt analytics tables and custom reports. custom_report_options defines a custom
    (user-defined) adAnalytics report and is only valid on a table object."""

    custom_report_options: Optional[LinkedInAdsOptionsLinkedInAdsCustomReportOptions] = None
    """(Optional) Custom report definition. Only valid on a table object. When set, the table is
    synthesized from /rest/adAnalytics using the finder, pivots, time granularity and metrics here.
    When unset, the table must match one of the connector's prebuilt sources."""

    lookback_window_days: Optional[int] = None
    """(Optional) Days to look back during incremental sync for late-arriving data. If not specified,
    defaults to 30 days."""

    sync_start_date: Optional[str] = None
    """(Optional) Start date for the initial sync of report tables, YYYY-MM-DD. Earliest date from
    which to sync historical data; overrides the default when set. For finder
    attributedRevenueMetrics, this must be between 30 and 366 days before today. If not specified,
    defaults to 1 year of history."""

    def as_dict(self) -> dict:
        """Serializes the LinkedInAdsOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.custom_report_options:
            body["custom_report_options"] = self.custom_report_options.as_dict()
        if self.lookback_window_days is not None:
            body["lookback_window_days"] = self.lookback_window_days
        if self.sync_start_date is not None:
            body["sync_start_date"] = self.sync_start_date
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LinkedInAdsOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.custom_report_options:
            body["custom_report_options"] = self.custom_report_options
        if self.lookback_window_days is not None:
            body["lookback_window_days"] = self.lookback_window_days
        if self.sync_start_date is not None:
            body["sync_start_date"] = self.sync_start_date
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LinkedInAdsOptions:
        """Deserializes the LinkedInAdsOptions from a dictionary."""
        return cls(
            custom_report_options=_from_dict(
                d, "custom_report_options", LinkedInAdsOptionsLinkedInAdsCustomReportOptions
            ),
            lookback_window_days=d.get("lookback_window_days", None),
            sync_start_date=d.get("sync_start_date", None),
        )


@dataclass
class LinkedInAdsOptionsLinkedInAdsCustomReportOptions:
    """User-defined custom report for the LinkedIn Ads connector. The destination table name comes from
    the enclosing TableSpec.destination_table, the start date from the enclosing
    LinkedInAdsOptions.sync_start_date, and the account it runs against from the source schema
    (namespace) -- none are repeated here."""

    finder: LinkedInAdsOptionsLinkedInAdsCustomReportOptionsLinkedInAdsFinder
    """(Required) adAnalytics finder. See LinkedInAdsFinder."""

    entity_granularity: Optional[List[LinkedInAdsOptionsLinkedInAdsCustomReportOptionsLinkedInAdsEntityGranularity]] = (
        None
    )
    """(Required) Entity pivots to group by; count/constraints depend on finder."""

    metrics: Optional[List[str]] = None
    """(Optional) LinkedIn metric names for the report. Open vocabulary (not an enum): the valid set is
    large (~100) and evolves with the LinkedIn adAnalytics API, so values are passed through
    verbatim. If empty, a pivot-safe default core set is ingested: impressions, clicks,
    costInLocalCurrency, externalWebsiteConversions (valid for every pivot). Ignored for
    attributedRevenueMetrics (always returns the full RevenueAttributionMetrics struct)."""

    time_granularity: Optional[LinkedInAdsOptionsLinkedInAdsCustomReportOptionsLinkedInAdsTimeGranularity] = None
    """(Optional) Time aggregation. Defaults to DAILY when unspecified. Used by analytics/statistics;
    ignored for attributedRevenueMetrics."""

    def as_dict(self) -> dict:
        """Serializes the LinkedInAdsOptionsLinkedInAdsCustomReportOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.entity_granularity:
            body["entity_granularity"] = [v.value for v in self.entity_granularity]
        if self.finder is not None:
            body["finder"] = self.finder.value
        if self.metrics:
            body["metrics"] = [v for v in self.metrics]
        if self.time_granularity is not None:
            body["time_granularity"] = self.time_granularity.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the LinkedInAdsOptionsLinkedInAdsCustomReportOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.entity_granularity:
            body["entity_granularity"] = self.entity_granularity
        if self.finder is not None:
            body["finder"] = self.finder
        if self.metrics:
            body["metrics"] = self.metrics
        if self.time_granularity is not None:
            body["time_granularity"] = self.time_granularity
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> LinkedInAdsOptionsLinkedInAdsCustomReportOptions:
        """Deserializes the LinkedInAdsOptionsLinkedInAdsCustomReportOptions from a dictionary."""
        return cls(
            entity_granularity=_repeated_enum(
                d, "entity_granularity", LinkedInAdsOptionsLinkedInAdsCustomReportOptionsLinkedInAdsEntityGranularity
            ),
            finder=_enum(d, "finder", LinkedInAdsOptionsLinkedInAdsCustomReportOptionsLinkedInAdsFinder),
            metrics=d.get("metrics", None),
            time_granularity=_enum(
                d, "time_granularity", LinkedInAdsOptionsLinkedInAdsCustomReportOptionsLinkedInAdsTimeGranularity
            ),
        )


class LinkedInAdsOptionsLinkedInAdsCustomReportOptionsLinkedInAdsEntityGranularity(Enum):
    """Entity pivot to group by."""

    CAMPAIGN = "CAMPAIGN"
    CAMPAIGN_GROUP = "CAMPAIGN_GROUP"
    CREATIVE = "CREATIVE"


class LinkedInAdsOptionsLinkedInAdsCustomReportOptionsLinkedInAdsFinder(Enum):
    """adAnalytics finder. Determines call shape, valid pivots, and metric requirements."""

    ANALYTICS = "ANALYTICS"
    ATTRIBUTED_REVENUE_METRICS = "ATTRIBUTED_REVENUE_METRICS"
    STATISTICS = "STATISTICS"


class LinkedInAdsOptionsLinkedInAdsCustomReportOptionsLinkedInAdsTimeGranularity(Enum):
    """Time aggregation. Used by analytics/statistics; ignored for attributedRevenueMetrics. Defaults
    to DAILY when unspecified."""

    ALL = "ALL"
    DAILY = "DAILY"
    MONTHLY = "MONTHLY"
    YEARLY = "YEARLY"


@dataclass
class ListGraphElementsResponse:
    """Response of ListGraphElements."""

    graph_elements: Optional[List[GraphElement]] = None
    """The graph elements. Across the pages of one request, each element is returned exactly once. An
    element's inputs can reference elements on any page."""

    next_page_token: Optional[str] = None
    """Token to retrieve the next page of elements. Unset on the last page."""

    def as_dict(self) -> dict:
        """Serializes the ListGraphElementsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.graph_elements:
            body["graph_elements"] = [v.as_dict() for v in self.graph_elements]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListGraphElementsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.graph_elements:
            body["graph_elements"] = self.graph_elements
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListGraphElementsResponse:
        """Deserializes the ListGraphElementsResponse from a dictionary."""
        return cls(
            graph_elements=_repeated_dict(d, "graph_elements", GraphElement),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class ListPipelineEventsResponse:
    events: Optional[List[PipelineEvent]] = None
    """The list of events matching the request criteria."""

    next_page_token: Optional[str] = None
    """If present, a token to fetch the next page of events."""

    prev_page_token: Optional[str] = None
    """If present, a token to fetch the previous page of events."""

    def as_dict(self) -> dict:
        """Serializes the ListPipelineEventsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.events:
            body["events"] = [v.as_dict() for v in self.events]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.prev_page_token is not None:
            body["prev_page_token"] = self.prev_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListPipelineEventsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.events:
            body["events"] = self.events
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.prev_page_token is not None:
            body["prev_page_token"] = self.prev_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListPipelineEventsResponse:
        """Deserializes the ListPipelineEventsResponse from a dictionary."""
        return cls(
            events=_repeated_dict(d, "events", PipelineEvent),
            next_page_token=d.get("next_page_token", None),
            prev_page_token=d.get("prev_page_token", None),
        )


@dataclass
class ListPipelinesResponse:
    next_page_token: Optional[str] = None
    """If present, a token to fetch the next page of pipelines."""

    statuses: Optional[List[PipelineStateInfo]] = None
    """The list of pipelines matching the request criteria."""

    def as_dict(self) -> dict:
        """Serializes the ListPipelinesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.statuses:
            body["statuses"] = [v.as_dict() for v in self.statuses]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListPipelinesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.statuses:
            body["statuses"] = self.statuses
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListPipelinesResponse:
        """Deserializes the ListPipelinesResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None), statuses=_repeated_dict(d, "statuses", PipelineStateInfo)
        )


@dataclass
class ListUpdatesResponse:
    next_page_token: Optional[str] = None
    """If present, then there are more results, and this a token to be used in a subsequent request to
    fetch the next page."""

    prev_page_token: Optional[str] = None
    """If present, then this token can be used in a subsequent request to fetch the previous page."""

    updates: Optional[List[UpdateInfo]] = None
    """The updates for the pipeline, ordered with the newest update first."""

    def as_dict(self) -> dict:
        """Serializes the ListUpdatesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.prev_page_token is not None:
            body["prev_page_token"] = self.prev_page_token
        if self.updates:
            body["updates"] = [v.as_dict() for v in self.updates]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListUpdatesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.prev_page_token is not None:
            body["prev_page_token"] = self.prev_page_token
        if self.updates:
            body["updates"] = self.updates
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListUpdatesResponse:
        """Deserializes the ListUpdatesResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            prev_page_token=d.get("prev_page_token", None),
            updates=_repeated_dict(d, "updates", UpdateInfo),
        )


@dataclass
class ManualTrigger:
    def as_dict(self) -> dict:
        """Serializes the ManualTrigger into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ManualTrigger into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ManualTrigger:
        """Deserializes the ManualTrigger from a dictionary."""
        return cls()


@dataclass
class MarketoOptions:
    """Marketo specific options for ingestion"""

    sync_start_date: Optional[str] = None
    """(Optional) Start date for the initial sync in YYYY-MM-DD format. This determines the earliest
    date from which to sync historical data. If not specified, complete history is ingested."""

    def as_dict(self) -> dict:
        """Serializes the MarketoOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.sync_start_date is not None:
            body["sync_start_date"] = self.sync_start_date
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MarketoOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.sync_start_date is not None:
            body["sync_start_date"] = self.sync_start_date
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MarketoOptions:
        """Deserializes the MarketoOptions from a dictionary."""
        return cls(sync_start_date=d.get("sync_start_date", None))


class MaturityLevel(Enum):
    """Maturity level for EventDetails."""

    DEPRECATED = "DEPRECATED"
    EVOLVING = "EVOLVING"
    STABLE = "STABLE"


@dataclass
class MetaMarketingOptions:
    """Meta Marketing (Meta Ads) specific options for ingestion"""

    action_attribution_windows: Optional[List[str]] = None
    """(Optional, DEPRECATED — use custom_report_options.action_attribution_windows) Action
    attribution windows for insights reporting (e.g. "28d_click", "1d_view")"""

    action_breakdowns: Optional[List[str]] = None
    """(Optional, DEPRECATED — use custom_report_options.action_breakdowns) Action breakdowns"""

    action_report_time: Optional[str] = None
    """(Optional, DEPRECATED — use custom_report_options.action_report_time) Timing used to report
    action statistics (impression, conversion, mixed, or lifetime)"""

    breakdowns: Optional[List[str]] = None
    """(Optional, DEPRECATED — use custom_report_options.breakdowns) Breakdowns to configure"""

    custom_insights_lookback_window: Optional[int] = None
    """(Optional) Window in days to revisit data during sync to capture updated conversion data from
    the API, shared by prebuilt and custom reports."""

    custom_report_options: Optional[MetaMarketingOptionsMetaMarketingCustomReportOptions] = None
    """(Optional) Per-table custom report definition. When set, defines the shape of the insights call
    for this table (level/fields/breakdowns/action_breakdowns/etc.). Supersedes the deprecated flat
    report-shape fields above."""

    level: Optional[str] = None
    """(Optional, DEPRECATED — use custom_report_options.level) Granularity of data to pull (account,
    ad, adset, campaign)"""

    start_date: Optional[str] = None
    """(Optional) Start date in yyyy-MM-dd format (e.g. 2025-01-15). Data added after this date will be
    ingested, shared by prebuilt and custom reports."""

    time_increment: Optional[str] = None
    """(Optional, DEPRECATED — use custom_report_options.time_increment) Value in string by which to
    aggregate statistics (can take all_days, monthly or number of days)"""

    def as_dict(self) -> dict:
        """Serializes the MetaMarketingOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.action_attribution_windows:
            body["action_attribution_windows"] = [v for v in self.action_attribution_windows]
        if self.action_breakdowns:
            body["action_breakdowns"] = [v for v in self.action_breakdowns]
        if self.action_report_time is not None:
            body["action_report_time"] = self.action_report_time
        if self.breakdowns:
            body["breakdowns"] = [v for v in self.breakdowns]
        if self.custom_insights_lookback_window is not None:
            body["custom_insights_lookback_window"] = self.custom_insights_lookback_window
        if self.custom_report_options:
            body["custom_report_options"] = self.custom_report_options.as_dict()
        if self.level is not None:
            body["level"] = self.level
        if self.start_date is not None:
            body["start_date"] = self.start_date
        if self.time_increment is not None:
            body["time_increment"] = self.time_increment
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MetaMarketingOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.action_attribution_windows:
            body["action_attribution_windows"] = self.action_attribution_windows
        if self.action_breakdowns:
            body["action_breakdowns"] = self.action_breakdowns
        if self.action_report_time is not None:
            body["action_report_time"] = self.action_report_time
        if self.breakdowns:
            body["breakdowns"] = self.breakdowns
        if self.custom_insights_lookback_window is not None:
            body["custom_insights_lookback_window"] = self.custom_insights_lookback_window
        if self.custom_report_options:
            body["custom_report_options"] = self.custom_report_options
        if self.level is not None:
            body["level"] = self.level
        if self.start_date is not None:
            body["start_date"] = self.start_date
        if self.time_increment is not None:
            body["time_increment"] = self.time_increment
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MetaMarketingOptions:
        """Deserializes the MetaMarketingOptions from a dictionary."""
        return cls(
            action_attribution_windows=d.get("action_attribution_windows", None),
            action_breakdowns=d.get("action_breakdowns", None),
            action_report_time=d.get("action_report_time", None),
            breakdowns=d.get("breakdowns", None),
            custom_insights_lookback_window=d.get("custom_insights_lookback_window", None),
            custom_report_options=_from_dict(
                d, "custom_report_options", MetaMarketingOptionsMetaMarketingCustomReportOptions
            ),
            level=d.get("level", None),
            start_date=d.get("start_date", None),
            time_increment=d.get("time_increment", None),
        )


@dataclass
class MetaMarketingOptionsMetaMarketingCustomReportOptions:
    """Defines the shape of a single Meta Ads custom report (one /insights call shape). start_date,
    custom_insights_lookback_window live on MetaMarketingOptions, not here. Metrics are not
    customer-selectable; the connector returns a fixed standard metric set."""

    action_attribution_windows: Optional[List[str]] = None
    """(Optional) Action attribution windows for insights reporting (e.g. "28d_click", "1d_view")"""

    action_breakdowns: Optional[List[str]] = None
    """(Optional) Action breakdowns to configure for data aggregation"""

    action_report_time: Optional[str] = None
    """(Optional) Timing used to report action statistics (impression, conversion, mixed, or lifetime)"""

    breakdowns: Optional[List[str]] = None
    """(Optional) Breakdowns to configure for data aggregation"""

    level: Optional[str] = None
    """(Optional) Granularity of data to pull (account, ad, adset, campaign)"""

    time_increment: Optional[str] = None
    """(Optional) Value in string by which to aggregate statistics (all_days, monthly or number of
    days)"""

    def as_dict(self) -> dict:
        """Serializes the MetaMarketingOptionsMetaMarketingCustomReportOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.action_attribution_windows:
            body["action_attribution_windows"] = [v for v in self.action_attribution_windows]
        if self.action_breakdowns:
            body["action_breakdowns"] = [v for v in self.action_breakdowns]
        if self.action_report_time is not None:
            body["action_report_time"] = self.action_report_time
        if self.breakdowns:
            body["breakdowns"] = [v for v in self.breakdowns]
        if self.level is not None:
            body["level"] = self.level
        if self.time_increment is not None:
            body["time_increment"] = self.time_increment
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MetaMarketingOptionsMetaMarketingCustomReportOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.action_attribution_windows:
            body["action_attribution_windows"] = self.action_attribution_windows
        if self.action_breakdowns:
            body["action_breakdowns"] = self.action_breakdowns
        if self.action_report_time is not None:
            body["action_report_time"] = self.action_report_time
        if self.breakdowns:
            body["breakdowns"] = self.breakdowns
        if self.level is not None:
            body["level"] = self.level
        if self.time_increment is not None:
            body["time_increment"] = self.time_increment
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MetaMarketingOptionsMetaMarketingCustomReportOptions:
        """Deserializes the MetaMarketingOptionsMetaMarketingCustomReportOptions from a dictionary."""
        return cls(
            action_attribution_windows=d.get("action_attribution_windows", None),
            action_breakdowns=d.get("action_breakdowns", None),
            action_report_time=d.get("action_report_time", None),
            breakdowns=d.get("breakdowns", None),
            level=d.get("level", None),
            time_increment=d.get("time_increment", None),
        )


@dataclass
class NotebookLibrary:
    path: Optional[str] = None
    """The absolute path of the source code."""

    def as_dict(self) -> dict:
        """Serializes the NotebookLibrary into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.path is not None:
            body["path"] = self.path
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the NotebookLibrary into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.path is not None:
            body["path"] = self.path
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> NotebookLibrary:
        """Deserializes the NotebookLibrary from a dictionary."""
        return cls(path=d.get("path", None))


@dataclass
class Notifications:
    alerts: Optional[List[str]] = None
    """A list of alerts that trigger the sending of notifications to the configured destinations. The
    supported alerts are:
    
    - ``on-update-success``: A pipeline update completes successfully.
    - ``on-update-failure``: Each time a pipeline update fails.
    - ``on-update-fatal-failure``: A pipeline update fails with a non-retryable (fatal) error.
    - ``on-flow-failure``: A single data flow fails."""

    email_recipients: Optional[List[str]] = None
    """A list of email addresses notified when a configured alert is triggered."""

    def as_dict(self) -> dict:
        """Serializes the Notifications into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.alerts:
            body["alerts"] = [v for v in self.alerts]
        if self.email_recipients:
            body["email_recipients"] = [v for v in self.email_recipients]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Notifications into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.alerts:
            body["alerts"] = self.alerts
        if self.email_recipients:
            body["email_recipients"] = self.email_recipients
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Notifications:
        """Deserializes the Notifications from a dictionary."""
        return cls(alerts=d.get("alerts", None), email_recipients=d.get("email_recipients", None))


@dataclass
class OneDriveOptions:
    entity_type: Optional[OneDriveOptionsOneDriveEntityType] = None
    """(Optional) The type of OneDrive entity to ingest. If not specified, defaults to FILE."""

    file_ingestion_options: Optional[FileIngestionOptions] = None
    """(Optional) File ingestion options for processing files."""

    url: Optional[str] = None
    """Required. The OneDrive URL."""

    def as_dict(self) -> dict:
        """Serializes the OneDriveOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.entity_type is not None:
            body["entity_type"] = self.entity_type.value
        if self.file_ingestion_options:
            body["file_ingestion_options"] = self.file_ingestion_options.as_dict()
        if self.url is not None:
            body["url"] = self.url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OneDriveOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.entity_type is not None:
            body["entity_type"] = self.entity_type
        if self.file_ingestion_options:
            body["file_ingestion_options"] = self.file_ingestion_options
        if self.url is not None:
            body["url"] = self.url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OneDriveOptions:
        """Deserializes the OneDriveOptions from a dictionary."""
        return cls(
            entity_type=_enum(d, "entity_type", OneDriveOptionsOneDriveEntityType),
            file_ingestion_options=_from_dict(d, "file_ingestion_options", FileIngestionOptions),
            url=d.get("url", None),
        )


class OneDriveOptionsOneDriveEntityType(Enum):
    """The type of OneDrive entity to ingest."""

    FILE = "FILE"
    FILE_METADATA = "FILE_METADATA"


@dataclass
class OperationTimeWindow:
    """Proto representing a window"""

    start_hour: int
    """An integer between 0 and 23 denoting the start hour for the window in the 24-hour day."""

    days_of_week: Optional[List[DayOfWeek]] = None
    """Days of week in which the window is allowed to happen If not specified all days of the week will
    be used."""

    time_zone_id: Optional[str] = None
    """Time zone id of window. See
    https://docs.databricks.com/sql/language-manual/sql-ref-syntax-aux-conf-mgmt-set-timezone.html
    for details. If not specified, UTC will be used."""

    def as_dict(self) -> dict:
        """Serializes the OperationTimeWindow into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.days_of_week:
            body["days_of_week"] = [v.value for v in self.days_of_week]
        if self.start_hour is not None:
            body["start_hour"] = self.start_hour
        if self.time_zone_id is not None:
            body["time_zone_id"] = self.time_zone_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OperationTimeWindow into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.days_of_week:
            body["days_of_week"] = self.days_of_week
        if self.start_hour is not None:
            body["start_hour"] = self.start_hour
        if self.time_zone_id is not None:
            body["time_zone_id"] = self.time_zone_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OperationTimeWindow:
        """Deserializes the OperationTimeWindow from a dictionary."""
        return cls(
            days_of_week=_repeated_enum(d, "days_of_week", DayOfWeek),
            start_hour=d.get("start_hour", None),
            time_zone_id=d.get("time_zone_id", None),
        )


@dataclass
class Origin:
    batch_id: Optional[int] = None
    """The id of a batch. Unique within a flow."""

    cloud: Optional[str] = None
    """The cloud provider, e.g., AWS or Azure."""

    cluster_id: Optional[str] = None
    """The id of the cluster where an execution happens. Unique within a region."""

    dataset_name: Optional[str] = None
    """The name of a dataset. Unique within a pipeline."""

    flow_id: Optional[str] = None
    """The id of the flow. Globally unique. Incremental queries will generally reuse the same id while
    complete queries will have a new id per update."""

    flow_name: Optional[str] = None
    """The name of the flow. Not unique."""

    host: Optional[str] = None
    """The optional host name where the event was triggered"""

    ingestion_source_catalog_name: Optional[str] = None
    """The name of the source catalog name (if known) from whose data ingestion is described by this
    event."""

    ingestion_source_connection_name: Optional[str] = None
    """The name of the source UC connection (if known) from whose data ingestion is described by this
    event."""

    ingestion_source_schema_name: Optional[str] = None
    """The name of the source schema name (if known) from whose data ingestion is described by this
    event."""

    ingestion_source_table_name: Optional[str] = None
    """The name of the source table name (if known) from whose data ingestion is described by this
    event."""

    ingestion_source_table_version: Optional[str] = None
    """An optional implementation-defined source table version of a dataset being (re)ingested."""

    maintenance_id: Optional[str] = None
    """The id of a maintenance run. Globally unique."""

    materialization_name: Optional[str] = None
    """Materialization name."""

    org_id: Optional[int] = None
    """The org id of the user. Unique within a cloud."""

    pipeline_id: Optional[str] = None
    """The id of the pipeline. Globally unique."""

    pipeline_name: Optional[str] = None
    """The name of the pipeline. Not unique."""

    region: Optional[str] = None
    """The cloud region."""

    request_id: Optional[str] = None
    """The id of the request that caused an update."""

    table_id: Optional[str] = None
    """The id of a (delta) table. Globally unique."""

    uc_resource_id: Optional[str] = None
    """The Unity Catalog id of the MV or ST being updated."""

    update_id: Optional[str] = None
    """The id of an execution. Globally unique."""

    def as_dict(self) -> dict:
        """Serializes the Origin into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.batch_id is not None:
            body["batch_id"] = self.batch_id
        if self.cloud is not None:
            body["cloud"] = self.cloud
        if self.cluster_id is not None:
            body["cluster_id"] = self.cluster_id
        if self.dataset_name is not None:
            body["dataset_name"] = self.dataset_name
        if self.flow_id is not None:
            body["flow_id"] = self.flow_id
        if self.flow_name is not None:
            body["flow_name"] = self.flow_name
        if self.host is not None:
            body["host"] = self.host
        if self.ingestion_source_catalog_name is not None:
            body["ingestion_source_catalog_name"] = self.ingestion_source_catalog_name
        if self.ingestion_source_connection_name is not None:
            body["ingestion_source_connection_name"] = self.ingestion_source_connection_name
        if self.ingestion_source_schema_name is not None:
            body["ingestion_source_schema_name"] = self.ingestion_source_schema_name
        if self.ingestion_source_table_name is not None:
            body["ingestion_source_table_name"] = self.ingestion_source_table_name
        if self.ingestion_source_table_version is not None:
            body["ingestion_source_table_version"] = self.ingestion_source_table_version
        if self.maintenance_id is not None:
            body["maintenance_id"] = self.maintenance_id
        if self.materialization_name is not None:
            body["materialization_name"] = self.materialization_name
        if self.org_id is not None:
            body["org_id"] = self.org_id
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.pipeline_name is not None:
            body["pipeline_name"] = self.pipeline_name
        if self.region is not None:
            body["region"] = self.region
        if self.request_id is not None:
            body["request_id"] = self.request_id
        if self.table_id is not None:
            body["table_id"] = self.table_id
        if self.uc_resource_id is not None:
            body["uc_resource_id"] = self.uc_resource_id
        if self.update_id is not None:
            body["update_id"] = self.update_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Origin into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.batch_id is not None:
            body["batch_id"] = self.batch_id
        if self.cloud is not None:
            body["cloud"] = self.cloud
        if self.cluster_id is not None:
            body["cluster_id"] = self.cluster_id
        if self.dataset_name is not None:
            body["dataset_name"] = self.dataset_name
        if self.flow_id is not None:
            body["flow_id"] = self.flow_id
        if self.flow_name is not None:
            body["flow_name"] = self.flow_name
        if self.host is not None:
            body["host"] = self.host
        if self.ingestion_source_catalog_name is not None:
            body["ingestion_source_catalog_name"] = self.ingestion_source_catalog_name
        if self.ingestion_source_connection_name is not None:
            body["ingestion_source_connection_name"] = self.ingestion_source_connection_name
        if self.ingestion_source_schema_name is not None:
            body["ingestion_source_schema_name"] = self.ingestion_source_schema_name
        if self.ingestion_source_table_name is not None:
            body["ingestion_source_table_name"] = self.ingestion_source_table_name
        if self.ingestion_source_table_version is not None:
            body["ingestion_source_table_version"] = self.ingestion_source_table_version
        if self.maintenance_id is not None:
            body["maintenance_id"] = self.maintenance_id
        if self.materialization_name is not None:
            body["materialization_name"] = self.materialization_name
        if self.org_id is not None:
            body["org_id"] = self.org_id
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.pipeline_name is not None:
            body["pipeline_name"] = self.pipeline_name
        if self.region is not None:
            body["region"] = self.region
        if self.request_id is not None:
            body["request_id"] = self.request_id
        if self.table_id is not None:
            body["table_id"] = self.table_id
        if self.uc_resource_id is not None:
            body["uc_resource_id"] = self.uc_resource_id
        if self.update_id is not None:
            body["update_id"] = self.update_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Origin:
        """Deserializes the Origin from a dictionary."""
        return cls(
            batch_id=_int64(d, "batch_id"),
            cloud=d.get("cloud", None),
            cluster_id=d.get("cluster_id", None),
            dataset_name=d.get("dataset_name", None),
            flow_id=d.get("flow_id", None),
            flow_name=d.get("flow_name", None),
            host=d.get("host", None),
            ingestion_source_catalog_name=d.get("ingestion_source_catalog_name", None),
            ingestion_source_connection_name=d.get("ingestion_source_connection_name", None),
            ingestion_source_schema_name=d.get("ingestion_source_schema_name", None),
            ingestion_source_table_name=d.get("ingestion_source_table_name", None),
            ingestion_source_table_version=d.get("ingestion_source_table_version", None),
            maintenance_id=d.get("maintenance_id", None),
            materialization_name=d.get("materialization_name", None),
            org_id=_int64(d, "org_id"),
            pipeline_id=d.get("pipeline_id", None),
            pipeline_name=d.get("pipeline_name", None),
            region=d.get("region", None),
            request_id=d.get("request_id", None),
            table_id=d.get("table_id", None),
            uc_resource_id=d.get("uc_resource_id", None),
            update_id=d.get("update_id", None),
        )


class OutlookAttachmentMode(Enum):
    """Attachment behavior mode for Outlook ingestion"""

    ALL = "ALL"
    INLINE_ONLY = "INLINE_ONLY"
    NONE = "NONE"
    NON_INLINE_ONLY = "NON_INLINE_ONLY"


class OutlookBodyFormat(Enum):
    """Body format for Outlook email content"""

    TEXT_HTML = "TEXT_HTML"
    TEXT_PLAIN = "TEXT_PLAIN"


@dataclass
class OutlookOptions:
    """Outlook specific options for ingestion"""

    attachment_mode: Optional[OutlookAttachmentMode] = None
    """(Optional) Controls which attachments to ingest. If not specified, defaults to ALL."""

    body_format: Optional[OutlookBodyFormat] = None
    """(Optional) Defines how the body_content column is populated. TEXT_HTML: Preserves full
    formatting, links, and styling. TEXT_PLAIN: Converts body to plain text. Recommended for AI/RAG
    pipelines to reduce token usage and noise."""

    folder_filter: Optional[List[str]] = None
    """Deprecated. Use include_folders instead."""

    include_folders: Optional[List[str]] = None
    """(Optional) Filter mail folders to include in the sync. If not specified, all folders will be
    synced. Examples: Inbox, Sent Items, Custom_Folder Filter semantics: OR between different
    folders."""

    include_mailboxes: Optional[List[str]] = None
    """(Optional) List of mailboxes to sync (e.g. mailbox email addresses or identifiers). If not
    specified, all accessible mailboxes are ingested. Filter semantics: OR between different
    mailboxes."""

    include_senders: Optional[List[str]] = None
    """(Optional) Filter emails by sender address. Uses exact email match. Examples: user@vendor.com,
    alerts@system.io, noreply@company.com If not specified, emails from all senders will be synced.
    Filter semantics: OR between different senders."""

    include_subjects: Optional[List[str]] = None
    """(Optional) Filter emails by subject line. Values ending with "*" use prefix match (subject
    starts with the part before "*"); otherwise substring match (subject contains the value).
    Examples: "Invoice" (substring), "Re:*" (prefix), "Support Ticket", "URGENT*" If not specified,
    emails with all subjects will be synced. Filter semantics: OR between different subjects."""

    sender_filter: Optional[List[str]] = None
    """Deprecated. Use include_senders instead."""

    start_date: Optional[str] = None
    """(Optional) Start date for the initial sync in YYYY-MM-DD format. Format: YYYY-MM-DD (e.g.,
    2024-01-01) This determines the earliest date from which to sync historical data. If not
    specified, complete history is ingested."""

    subject_filter: Optional[List[str]] = None
    """Deprecated. Use include_subjects instead."""

    def as_dict(self) -> dict:
        """Serializes the OutlookOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.attachment_mode is not None:
            body["attachment_mode"] = self.attachment_mode.value
        if self.body_format is not None:
            body["body_format"] = self.body_format.value
        if self.folder_filter:
            body["folder_filter"] = [v for v in self.folder_filter]
        if self.include_folders:
            body["include_folders"] = [v for v in self.include_folders]
        if self.include_mailboxes:
            body["include_mailboxes"] = [v for v in self.include_mailboxes]
        if self.include_senders:
            body["include_senders"] = [v for v in self.include_senders]
        if self.include_subjects:
            body["include_subjects"] = [v for v in self.include_subjects]
        if self.sender_filter:
            body["sender_filter"] = [v for v in self.sender_filter]
        if self.start_date is not None:
            body["start_date"] = self.start_date
        if self.subject_filter:
            body["subject_filter"] = [v for v in self.subject_filter]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OutlookOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.attachment_mode is not None:
            body["attachment_mode"] = self.attachment_mode
        if self.body_format is not None:
            body["body_format"] = self.body_format
        if self.folder_filter:
            body["folder_filter"] = self.folder_filter
        if self.include_folders:
            body["include_folders"] = self.include_folders
        if self.include_mailboxes:
            body["include_mailboxes"] = self.include_mailboxes
        if self.include_senders:
            body["include_senders"] = self.include_senders
        if self.include_subjects:
            body["include_subjects"] = self.include_subjects
        if self.sender_filter:
            body["sender_filter"] = self.sender_filter
        if self.start_date is not None:
            body["start_date"] = self.start_date
        if self.subject_filter:
            body["subject_filter"] = self.subject_filter
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OutlookOptions:
        """Deserializes the OutlookOptions from a dictionary."""
        return cls(
            attachment_mode=_enum(d, "attachment_mode", OutlookAttachmentMode),
            body_format=_enum(d, "body_format", OutlookBodyFormat),
            folder_filter=d.get("folder_filter", None),
            include_folders=d.get("include_folders", None),
            include_mailboxes=d.get("include_mailboxes", None),
            include_senders=d.get("include_senders", None),
            include_subjects=d.get("include_subjects", None),
            sender_filter=d.get("sender_filter", None),
            start_date=d.get("start_date", None),
            subject_filter=d.get("subject_filter", None),
        )


class ParseMode(Enum):
    """Determines how errors encountered while deserializing records are handled."""

    FAILFAST = "FAILFAST"
    PERMISSIVE = "PERMISSIVE"


@dataclass
class PathPattern:
    include: Optional[str] = None
    """The source code to include for pipelines"""

    def as_dict(self) -> dict:
        """Serializes the PathPattern into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.include is not None:
            body["include"] = self.include
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PathPattern into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.include is not None:
            body["include"] = self.include
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PathPattern:
        """Deserializes the PathPattern from a dictionary."""
        return cls(include=d.get("include", None))


@dataclass
class PipelineAccessControlRequest:
    group_name: Optional[str] = None
    """name of the group"""

    permission_level: Optional[PipelinePermissionLevel] = None

    service_principal_name: Optional[str] = None
    """application ID of a service principal"""

    user_name: Optional[str] = None
    """name of the user"""

    def as_dict(self) -> dict:
        """Serializes the PipelineAccessControlRequest into a dictionary suitable for use as a JSON request body."""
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
        """Serializes the PipelineAccessControlRequest into a shallow dictionary of its immediate attributes."""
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
    def from_dict(cls, d: Dict[str, Any]) -> PipelineAccessControlRequest:
        """Deserializes the PipelineAccessControlRequest from a dictionary."""
        return cls(
            group_name=d.get("group_name", None),
            permission_level=_enum(d, "permission_level", PipelinePermissionLevel),
            service_principal_name=d.get("service_principal_name", None),
            user_name=d.get("user_name", None),
        )


@dataclass
class PipelineAccessControlResponse:
    all_permissions: Optional[List[PipelinePermission]] = None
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
        """Serializes the PipelineAccessControlResponse into a dictionary suitable for use as a JSON request body."""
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
        """Serializes the PipelineAccessControlResponse into a shallow dictionary of its immediate attributes."""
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
    def from_dict(cls, d: Dict[str, Any]) -> PipelineAccessControlResponse:
        """Deserializes the PipelineAccessControlResponse from a dictionary."""
        return cls(
            all_permissions=_repeated_dict(d, "all_permissions", PipelinePermission),
            display_name=d.get("display_name", None),
            group_name=d.get("group_name", None),
            service_principal_name=d.get("service_principal_name", None),
            user_name=d.get("user_name", None),
        )


@dataclass
class PipelineCluster:
    apply_policy_default_values: Optional[bool] = None
    """Note: This field won't be persisted. Only API users will check this field."""

    autoscale: Optional[PipelineClusterAutoscale] = None
    """Parameters needed in order to automatically scale clusters up and down based on load. Note:
    autoscaling works best with DB runtime versions 3.0 or later."""

    aws_attributes: Optional[compute.AwsAttributes] = None
    """Attributes related to clusters running on Amazon Web Services. If not specified at cluster
    creation, a set of default values will be used."""

    azure_attributes: Optional[compute.AzureAttributes] = None
    """Attributes related to clusters running on Microsoft Azure. If not specified at cluster creation,
    a set of default values will be used."""

    cluster_log_conf: Optional[compute.ClusterLogConf] = None
    """The configuration for delivering spark logs to a long-term storage destination. Only dbfs
    destinations are supported. Only one destination can be specified for one cluster. If the conf
    is given, the logs will be delivered to the destination every ``5 mins``. The destination of
    driver logs is ``$destination/$clusterId/driver``, while the destination of executor logs is
    ``$destination/$clusterId/executor``."""

    custom_tags: Optional[Dict[str, str]] = None
    """Additional tags for cluster resources. Databricks will tag all cluster resources (e.g., AWS
    instances and EBS volumes) with these tags in addition to ``default_tags``. Notes:
    
    - Currently, Databricks allows at most 45 custom tags
    - Clusters can only reuse cloud resources if the resources' tags are a subset of the cluster
      tags"""

    driver_instance_pool_id: Optional[str] = None
    """The optional ID of the instance pool for the driver of the cluster belongs. The pool cluster
    uses the instance pool with id (instance_pool_id) if the driver pool is not assigned."""

    driver_node_type_id: Optional[str] = None
    """The node type of the Spark driver. Note that this field is optional; if unset, the driver node
    type will be set as the same value as ``node_type_id`` defined above."""

    enable_local_disk_encryption: Optional[bool] = None
    """Whether to enable local disk encryption for the cluster."""

    gcp_attributes: Optional[compute.GcpAttributes] = None
    """Attributes related to clusters running on Google Cloud Platform. If not specified at cluster
    creation, a set of default values will be used."""

    init_scripts: Optional[List[compute.InitScriptInfo]] = None
    """The configuration for storing init scripts. Any number of destinations can be specified. The
    scripts are executed sequentially in the order provided. If ``cluster_log_conf`` is specified,
    init script logs are sent to ``<destination>/<cluster-ID>/init_scripts``."""

    instance_pool_id: Optional[str] = None
    """The optional ID of the instance pool to which the cluster belongs."""

    label: Optional[str] = None
    """A label for the cluster specification, either ``default`` to configure the default cluster
    settings applied to both the update and maintenance clusters, ``updates`` to configure the
    update cluster, or ``maintenance`` to configure the maintenance cluster. This field is optional.
    The default value is ``default``."""

    node_type_id: Optional[str] = None
    """This field encodes, through a single value, the resources available to each of the Spark nodes
    in this cluster. For example, the Spark nodes can be provisioned and optimized for memory or
    compute intensive workloads. A list of available node types can be retrieved by using the
    :method:clusters/listNodeTypes API call."""

    num_workers: Optional[int] = None
    """Number of worker nodes that this cluster should have. A cluster has one Spark Driver and
    ``num_workers`` Executors for a total of ``num_workers`` + 1 Spark nodes.
    
    Note: When reading the properties of a cluster, this field reflects the desired number of
    workers rather than the actual current number of workers. For instance, if a cluster is resized
    from 5 to 10 workers, this field will immediately be updated to reflect the target size of 10
    workers, whereas the workers listed in ``spark_info`` will gradually increase from 5 to 10 as
    the new nodes are provisioned."""

    policy_id: Optional[str] = None
    """The ID of the cluster policy used to create the cluster if applicable."""

    spark_conf: Optional[Dict[str, str]] = None
    """An object containing a set of optional, user-specified Spark configuration key-value pairs. See
    :method:clusters/create for more details."""

    spark_env_vars: Optional[Dict[str, str]] = None
    """An object containing a set of optional, user-specified environment variable key-value pairs.
    Please note that key-value pair of the form (X,Y) will be exported as is (i.e., ``export
    X='Y'``) while launching the driver and workers.
    
    In order to specify an additional set of ``SPARK_DAEMON_JAVA_OPTS``, we recommend appending them
    to ``$SPARK_DAEMON_JAVA_OPTS`` as shown in the example below. This ensures that all default
    databricks managed environmental variables are included as well.
    
    Example Spark environment variables: ``{"SPARK_WORKER_MEMORY": "28000m", "SPARK_LOCAL_DIRS":
    "/local_disk0"}`` or ``{"SPARK_DAEMON_JAVA_OPTS": "$SPARK_DAEMON_JAVA_OPTS
    -Dspark.shuffle.service.enabled=true"}``"""

    ssh_public_keys: Optional[List[str]] = None
    """SSH public key contents that will be added to each Spark node in this cluster. The corresponding
    private keys can be used to login with the user name ``ubuntu`` on port ``2200``. Up to 10 keys
    can be specified."""

    def as_dict(self) -> dict:
        """Serializes the PipelineCluster into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.apply_policy_default_values is not None:
            body["apply_policy_default_values"] = self.apply_policy_default_values
        if self.autoscale:
            body["autoscale"] = self.autoscale.as_dict()
        if self.aws_attributes:
            body["aws_attributes"] = self.aws_attributes.as_dict()
        if self.azure_attributes:
            body["azure_attributes"] = self.azure_attributes.as_dict()
        if self.cluster_log_conf:
            body["cluster_log_conf"] = self.cluster_log_conf.as_dict()
        if self.custom_tags:
            body["custom_tags"] = self.custom_tags
        if self.driver_instance_pool_id is not None:
            body["driver_instance_pool_id"] = self.driver_instance_pool_id
        if self.driver_node_type_id is not None:
            body["driver_node_type_id"] = self.driver_node_type_id
        if self.enable_local_disk_encryption is not None:
            body["enable_local_disk_encryption"] = self.enable_local_disk_encryption
        if self.gcp_attributes:
            body["gcp_attributes"] = self.gcp_attributes.as_dict()
        if self.init_scripts:
            body["init_scripts"] = [v.as_dict() for v in self.init_scripts]
        if self.instance_pool_id is not None:
            body["instance_pool_id"] = self.instance_pool_id
        if self.label is not None:
            body["label"] = self.label
        if self.node_type_id is not None:
            body["node_type_id"] = self.node_type_id
        if self.num_workers is not None:
            body["num_workers"] = self.num_workers
        if self.policy_id is not None:
            body["policy_id"] = self.policy_id
        if self.spark_conf:
            body["spark_conf"] = self.spark_conf
        if self.spark_env_vars:
            body["spark_env_vars"] = self.spark_env_vars
        if self.ssh_public_keys:
            body["ssh_public_keys"] = [v for v in self.ssh_public_keys]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineCluster into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.apply_policy_default_values is not None:
            body["apply_policy_default_values"] = self.apply_policy_default_values
        if self.autoscale:
            body["autoscale"] = self.autoscale
        if self.aws_attributes:
            body["aws_attributes"] = self.aws_attributes
        if self.azure_attributes:
            body["azure_attributes"] = self.azure_attributes
        if self.cluster_log_conf:
            body["cluster_log_conf"] = self.cluster_log_conf
        if self.custom_tags:
            body["custom_tags"] = self.custom_tags
        if self.driver_instance_pool_id is not None:
            body["driver_instance_pool_id"] = self.driver_instance_pool_id
        if self.driver_node_type_id is not None:
            body["driver_node_type_id"] = self.driver_node_type_id
        if self.enable_local_disk_encryption is not None:
            body["enable_local_disk_encryption"] = self.enable_local_disk_encryption
        if self.gcp_attributes:
            body["gcp_attributes"] = self.gcp_attributes
        if self.init_scripts:
            body["init_scripts"] = self.init_scripts
        if self.instance_pool_id is not None:
            body["instance_pool_id"] = self.instance_pool_id
        if self.label is not None:
            body["label"] = self.label
        if self.node_type_id is not None:
            body["node_type_id"] = self.node_type_id
        if self.num_workers is not None:
            body["num_workers"] = self.num_workers
        if self.policy_id is not None:
            body["policy_id"] = self.policy_id
        if self.spark_conf:
            body["spark_conf"] = self.spark_conf
        if self.spark_env_vars:
            body["spark_env_vars"] = self.spark_env_vars
        if self.ssh_public_keys:
            body["ssh_public_keys"] = self.ssh_public_keys
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineCluster:
        """Deserializes the PipelineCluster from a dictionary."""
        return cls(
            apply_policy_default_values=d.get("apply_policy_default_values", None),
            autoscale=_from_dict(d, "autoscale", PipelineClusterAutoscale),
            aws_attributes=_from_dict(d, "aws_attributes", compute.AwsAttributes),
            azure_attributes=_from_dict(d, "azure_attributes", compute.AzureAttributes),
            cluster_log_conf=_from_dict(d, "cluster_log_conf", compute.ClusterLogConf),
            custom_tags=d.get("custom_tags", None),
            driver_instance_pool_id=d.get("driver_instance_pool_id", None),
            driver_node_type_id=d.get("driver_node_type_id", None),
            enable_local_disk_encryption=d.get("enable_local_disk_encryption", None),
            gcp_attributes=_from_dict(d, "gcp_attributes", compute.GcpAttributes),
            init_scripts=_repeated_dict(d, "init_scripts", compute.InitScriptInfo),
            instance_pool_id=d.get("instance_pool_id", None),
            label=d.get("label", None),
            node_type_id=d.get("node_type_id", None),
            num_workers=d.get("num_workers", None),
            policy_id=d.get("policy_id", None),
            spark_conf=d.get("spark_conf", None),
            spark_env_vars=d.get("spark_env_vars", None),
            ssh_public_keys=d.get("ssh_public_keys", None),
        )


@dataclass
class PipelineClusterAutoscale:
    min_workers: int
    """The minimum number of workers the cluster can scale down to when underutilized. It is also the
    initial number of workers the cluster will have after creation."""

    max_workers: int
    """The maximum number of workers to which the cluster can scale up when overloaded. ``max_workers``
    must be strictly greater than ``min_workers``."""

    mode: Optional[PipelineClusterAutoscaleMode] = None
    """Databricks Enhanced Autoscaling optimizes cluster utilization by automatically allocating
    cluster resources based on workload volume, with minimal impact to the data processing latency
    of your pipelines. Enhanced Autoscaling is available for ``updates`` clusters only. The legacy
    autoscaling feature is used for ``maintenance`` clusters."""

    def as_dict(self) -> dict:
        """Serializes the PipelineClusterAutoscale into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.max_workers is not None:
            body["max_workers"] = self.max_workers
        if self.min_workers is not None:
            body["min_workers"] = self.min_workers
        if self.mode is not None:
            body["mode"] = self.mode.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineClusterAutoscale into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.max_workers is not None:
            body["max_workers"] = self.max_workers
        if self.min_workers is not None:
            body["min_workers"] = self.min_workers
        if self.mode is not None:
            body["mode"] = self.mode
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineClusterAutoscale:
        """Deserializes the PipelineClusterAutoscale from a dictionary."""
        return cls(
            max_workers=d.get("max_workers", None),
            min_workers=d.get("min_workers", None),
            mode=_enum(d, "mode", PipelineClusterAutoscaleMode),
        )


class PipelineClusterAutoscaleMode(Enum):
    """Databricks Enhanced Autoscaling optimizes cluster utilization by automatically allocating
    cluster resources based on workload volume, with minimal impact to the data processing latency
    of your pipelines. Enhanced Autoscaling is available for ``updates`` clusters only. The legacy
    autoscaling feature is used for ``maintenance`` clusters."""

    ENHANCED = "ENHANCED"
    LEGACY = "LEGACY"


@dataclass
class PipelineDeployment:
    kind: DeploymentKind
    """The deployment method that manages the pipeline."""

    deployment_id: Optional[str] = None
    """ID of the deployment that manages this pipeline. Only set when ``kind`` is ``BUNDLE``. Used to
    look up deployment metadata from the Deployment Metadata service."""

    metadata_file_path: Optional[str] = None
    """The path to the file containing metadata about the deployment."""

    version_id: Optional[str] = None
    """ID of the version of the deployment that produced this pipeline. Only set when ``kind`` is
    ``BUNDLE``. Identifies a specific snapshot of the deployment in the Deployment Metadata service."""

    def as_dict(self) -> dict:
        """Serializes the PipelineDeployment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.deployment_id is not None:
            body["deployment_id"] = self.deployment_id
        if self.kind is not None:
            body["kind"] = self.kind.value
        if self.metadata_file_path is not None:
            body["metadata_file_path"] = self.metadata_file_path
        if self.version_id is not None:
            body["version_id"] = self.version_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineDeployment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.deployment_id is not None:
            body["deployment_id"] = self.deployment_id
        if self.kind is not None:
            body["kind"] = self.kind
        if self.metadata_file_path is not None:
            body["metadata_file_path"] = self.metadata_file_path
        if self.version_id is not None:
            body["version_id"] = self.version_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineDeployment:
        """Deserializes the PipelineDeployment from a dictionary."""
        return cls(
            deployment_id=d.get("deployment_id", None),
            kind=_enum(d, "kind", DeploymentKind),
            metadata_file_path=d.get("metadata_file_path", None),
            version_id=d.get("version_id", None),
        )


@dataclass
class PipelineEvent:
    error: Optional[ErrorDetail] = None
    """Information about an error captured by the event."""

    event_type: Optional[str] = None
    """The event type. Should always correspond to the details"""

    id: Optional[str] = None
    """A time-based, globally unique id."""

    level: Optional[EventLevel] = None
    """The severity level of the event."""

    maturity_level: Optional[MaturityLevel] = None
    """Maturity level for event_type."""

    message: Optional[str] = None
    """The display message associated with the event."""

    origin: Optional[Origin] = None
    """Describes where the event originates from."""

    sequence: Optional[Sequencing] = None
    """A sequencing object to identify and order events."""

    timestamp: Optional[str] = None
    """The time of the event."""

    truncation: Optional[Truncation] = None
    """Information about which fields were truncated from this event due to size constraints. If empty
    or absent, no truncation occurred. See https://docs.databricks.com/en/ldp/monitor-event-logs for
    information on retrieving complete event data."""

    def as_dict(self) -> dict:
        """Serializes the PipelineEvent into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.error:
            body["error"] = self.error.as_dict()
        if self.event_type is not None:
            body["event_type"] = self.event_type
        if self.id is not None:
            body["id"] = self.id
        if self.level is not None:
            body["level"] = self.level.value
        if self.maturity_level is not None:
            body["maturity_level"] = self.maturity_level.value
        if self.message is not None:
            body["message"] = self.message
        if self.origin:
            body["origin"] = self.origin.as_dict()
        if self.sequence:
            body["sequence"] = self.sequence.as_dict()
        if self.timestamp is not None:
            body["timestamp"] = self.timestamp
        if self.truncation:
            body["truncation"] = self.truncation.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineEvent into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.error:
            body["error"] = self.error
        if self.event_type is not None:
            body["event_type"] = self.event_type
        if self.id is not None:
            body["id"] = self.id
        if self.level is not None:
            body["level"] = self.level
        if self.maturity_level is not None:
            body["maturity_level"] = self.maturity_level
        if self.message is not None:
            body["message"] = self.message
        if self.origin:
            body["origin"] = self.origin
        if self.sequence:
            body["sequence"] = self.sequence
        if self.timestamp is not None:
            body["timestamp"] = self.timestamp
        if self.truncation:
            body["truncation"] = self.truncation
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineEvent:
        """Deserializes the PipelineEvent from a dictionary."""
        return cls(
            error=_from_dict(d, "error", ErrorDetail),
            event_type=d.get("event_type", None),
            id=d.get("id", None),
            level=_enum(d, "level", EventLevel),
            maturity_level=_enum(d, "maturity_level", MaturityLevel),
            message=d.get("message", None),
            origin=_from_dict(d, "origin", Origin),
            sequence=_from_dict(d, "sequence", Sequencing),
            timestamp=d.get("timestamp", None),
            truncation=_from_dict(d, "truncation", Truncation),
        )


@dataclass
class PipelineLibrary:
    file: Optional[FileLibrary] = None
    """The path to a file that defines a pipeline and is stored in the Databricks Repos."""

    glob: Optional[PathPattern] = None
    """The unified field to include source codes. Each entry can be a notebook path, a file path, or a
    folder path that ends ``/**``. This field cannot be used together with ``notebook`` or ``file``."""

    jar: Optional[str] = None
    """URI of the jar to be installed. Currently only DBFS is supported."""

    maven: Optional[compute.MavenLibrary] = None
    """Specification of a maven library to be installed."""

    notebook: Optional[NotebookLibrary] = None
    """The path to a notebook that defines a pipeline and is stored in the Databricks workspace."""

    whl: Optional[str] = None
    """URI of the whl to be installed."""

    def as_dict(self) -> dict:
        """Serializes the PipelineLibrary into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.file:
            body["file"] = self.file.as_dict()
        if self.glob:
            body["glob"] = self.glob.as_dict()
        if self.jar is not None:
            body["jar"] = self.jar
        if self.maven:
            body["maven"] = self.maven.as_dict()
        if self.notebook:
            body["notebook"] = self.notebook.as_dict()
        if self.whl is not None:
            body["whl"] = self.whl
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineLibrary into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.file:
            body["file"] = self.file
        if self.glob:
            body["glob"] = self.glob
        if self.jar is not None:
            body["jar"] = self.jar
        if self.maven:
            body["maven"] = self.maven
        if self.notebook:
            body["notebook"] = self.notebook
        if self.whl is not None:
            body["whl"] = self.whl
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineLibrary:
        """Deserializes the PipelineLibrary from a dictionary."""
        return cls(
            file=_from_dict(d, "file", FileLibrary),
            glob=_from_dict(d, "glob", PathPattern),
            jar=d.get("jar", None),
            maven=_from_dict(d, "maven", compute.MavenLibrary),
            notebook=_from_dict(d, "notebook", NotebookLibrary),
            whl=d.get("whl", None),
        )


@dataclass
class PipelinePermission:
    inherited: Optional[bool] = None

    inherited_from_object: Optional[List[str]] = None

    permission_level: Optional[PipelinePermissionLevel] = None

    def as_dict(self) -> dict:
        """Serializes the PipelinePermission into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.inherited is not None:
            body["inherited"] = self.inherited
        if self.inherited_from_object:
            body["inherited_from_object"] = [v for v in self.inherited_from_object]
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelinePermission into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.inherited is not None:
            body["inherited"] = self.inherited
        if self.inherited_from_object:
            body["inherited_from_object"] = self.inherited_from_object
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelinePermission:
        """Deserializes the PipelinePermission from a dictionary."""
        return cls(
            inherited=d.get("inherited", None),
            inherited_from_object=d.get("inherited_from_object", None),
            permission_level=_enum(d, "permission_level", PipelinePermissionLevel),
        )


class PipelinePermissionLevel(Enum):
    """Permission level. ``CAN_EDIT`` is supported only for pipelines stored in folders."""

    CAN_EDIT = "CAN_EDIT"
    CAN_MANAGE = "CAN_MANAGE"
    CAN_RUN = "CAN_RUN"
    CAN_VIEW = "CAN_VIEW"
    IS_OWNER = "IS_OWNER"


@dataclass
class PipelinePermissions:
    access_control_list: Optional[List[PipelineAccessControlResponse]] = None

    object_id: Optional[str] = None

    object_type: Optional[str] = None

    def as_dict(self) -> dict:
        """Serializes the PipelinePermissions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_control_list:
            body["access_control_list"] = [v.as_dict() for v in self.access_control_list]
        if self.object_id is not None:
            body["object_id"] = self.object_id
        if self.object_type is not None:
            body["object_type"] = self.object_type
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelinePermissions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_control_list:
            body["access_control_list"] = self.access_control_list
        if self.object_id is not None:
            body["object_id"] = self.object_id
        if self.object_type is not None:
            body["object_type"] = self.object_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelinePermissions:
        """Deserializes the PipelinePermissions from a dictionary."""
        return cls(
            access_control_list=_repeated_dict(d, "access_control_list", PipelineAccessControlResponse),
            object_id=d.get("object_id", None),
            object_type=d.get("object_type", None),
        )


@dataclass
class PipelinePermissionsDescription:
    description: Optional[str] = None

    permission_level: Optional[PipelinePermissionLevel] = None

    def as_dict(self) -> dict:
        """Serializes the PipelinePermissionsDescription into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.description is not None:
            body["description"] = self.description
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelinePermissionsDescription into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.description is not None:
            body["description"] = self.description
        if self.permission_level is not None:
            body["permission_level"] = self.permission_level
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelinePermissionsDescription:
        """Deserializes the PipelinePermissionsDescription from a dictionary."""
        return cls(
            description=d.get("description", None),
            permission_level=_enum(d, "permission_level", PipelinePermissionLevel),
        )


@dataclass
class PipelineSpec:
    budget_policy_id: Optional[str] = None
    """ID (UUID) of the serverless budget policy applied to this pipeline. Only supported for
    serverless pipelines."""

    catalog: Optional[str] = None
    """A catalog in Unity Catalog to publish data from this pipeline to. Tables are published to the
    schema set in ``schema`` (or the legacy ``target``) inside this catalog, for example
    ``catalog``.``schema``.``table``; source code can also use fully qualified names to write to
    other schemas and catalogs. If ``catalog`` is not specified, the pipeline uses the legacy Hive
    metastore."""

    channel: Optional[str] = None
    """Release channel that selects the pipeline runtime version: ``CURRENT`` (the default) or
    ``PREVIEW``, which runs on the upcoming runtime release."""

    clusters: Optional[List[PipelineCluster]] = None
    """Cluster settings for this pipeline deployment. Applies to classic (non-serverless) pipelines.
    Omit this field when ``serverless`` is ``true``."""

    configuration: Optional[Dict[str, str]] = None
    """String-String configuration for this pipeline execution."""

    continuous: Optional[bool] = None
    """Whether the pipeline is continuous or triggered. This replaces ``trigger``.
    
    Deprecated: wrap the pipeline in a continuous job instead, which also lets you take advantage of
    job-level settings such as performance mode. When the pipeline is started by a continuous job,
    the job's setting takes precedence and this field is ignored."""

    deployment: Optional[PipelineDeployment] = None
    """Deployment type of this pipeline."""

    development: Optional[bool] = None
    """Whether the pipeline is in Development mode. Defaults to false.
    
    Deprecated: set development mode for each update instead."""

    edition: Optional[str] = None
    """Pipeline product edition: ``CORE``, ``PRO``, or ``ADVANCED``. Serverless pipelines require
    ``ADVANCED``."""

    environment: Optional[PipelinesEnvironment] = None
    """Environment specification for this pipeline used to install dependencies."""

    event_log: Optional[EventLogSpec] = None
    """Event log configuration for this pipeline"""

    filters: Optional[Filters] = None
    """Filters on which Pipeline packages to include in the deployed graph."""

    gateway_definition: Optional[IngestionGatewayPipelineDefinition] = None
    """The definition of a gateway pipeline to support change data capture."""

    id: Optional[str] = None
    """Unique identifier for this pipeline."""

    ingestion_definition: Optional[IngestionPipelineDefinition] = None
    """The configuration for a managed ingestion pipeline. These settings cannot be used with the
    'libraries', 'schema', 'target', or 'catalog' settings."""

    libraries: Optional[List[PipelineLibrary]] = None
    """Libraries or code needed by this deployment."""

    name: Optional[str] = None
    """Friendly identifier for this pipeline."""

    notifications: Optional[List[Notifications]] = None
    """List of notification settings for this pipeline."""

    parent_path: Optional[str] = None
    """Path of the pipeline parent folder in workspace file tree.
    
    If absent, the pipeline doesn't have a parent folder.
    
    Example: /Workspace/Projects/my_project"""

    photon: Optional[bool] = None
    """Whether Photon is enabled for this pipeline."""

    restart_window: Optional[RestartWindow] = None
    """Restart window of this pipeline."""

    root_path: Optional[str] = None
    """Root path for this pipeline. This is used as the root directory when editing the pipeline in the
    Databricks user interface and it is added to sys.path when executing Python sources during
    pipeline execution."""

    schema: Optional[str] = None
    """The default schema (database) where tables are read from or published to."""

    serverless: Optional[bool] = None
    """Whether serverless compute is enabled for this pipeline. Serverless is the recommended compute
    for new pipelines; set this to ``true`` to run the pipeline on serverless. For notebook/file
    pipelines, omitting this field uses classic compute configured through the ``clusters`` field.
    When ``true``, omit ``clusters``; Photon is always enabled."""

    serverless_compute_id: Optional[str] = None
    """Serverless compute ID specified by the user for serverless pipelines. Use compute_policy_id
    instead. Only one of these fields may be set."""

    storage: Optional[str] = None
    """DBFS root directory for storing checkpoints and tables."""

    tags: Optional[Dict[str, str]] = None
    """A map of tags associated with the pipeline. These are forwarded to the cluster as cluster tags,
    and are therefore subject to the same limitations. A maximum of 25 tags can be added to the
    pipeline."""

    target: Optional[str] = None
    """Target schema (database) to add tables in this pipeline to. Exactly one of ``schema`` or
    ``target`` must be specified. To publish to Unity Catalog, also specify ``catalog``. This legacy
    field is deprecated for pipeline creation in favor of the ``schema`` field."""

    testing: Optional[PipelineTesting] = None
    """Test configuration for this pipeline. Used only by test-only updates."""

    trigger: Optional[PipelineTrigger] = None
    """Which pipeline trigger to use. Deprecated: Use ``continuous`` instead."""

    usage_policy_id: Optional[str] = None
    """Usage policy of this pipeline."""

    def as_dict(self) -> dict:
        """Serializes the PipelineSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.budget_policy_id is not None:
            body["budget_policy_id"] = self.budget_policy_id
        if self.catalog is not None:
            body["catalog"] = self.catalog
        if self.channel is not None:
            body["channel"] = self.channel
        if self.clusters:
            body["clusters"] = [v.as_dict() for v in self.clusters]
        if self.configuration:
            body["configuration"] = self.configuration
        if self.continuous is not None:
            body["continuous"] = self.continuous
        if self.deployment:
            body["deployment"] = self.deployment.as_dict()
        if self.development is not None:
            body["development"] = self.development
        if self.edition is not None:
            body["edition"] = self.edition
        if self.environment:
            body["environment"] = self.environment.as_dict()
        if self.event_log:
            body["event_log"] = self.event_log.as_dict()
        if self.filters:
            body["filters"] = self.filters.as_dict()
        if self.gateway_definition:
            body["gateway_definition"] = self.gateway_definition.as_dict()
        if self.id is not None:
            body["id"] = self.id
        if self.ingestion_definition:
            body["ingestion_definition"] = self.ingestion_definition.as_dict()
        if self.libraries:
            body["libraries"] = [v.as_dict() for v in self.libraries]
        if self.name is not None:
            body["name"] = self.name
        if self.notifications:
            body["notifications"] = [v.as_dict() for v in self.notifications]
        if self.parent_path is not None:
            body["parent_path"] = self.parent_path
        if self.photon is not None:
            body["photon"] = self.photon
        if self.restart_window:
            body["restart_window"] = self.restart_window.as_dict()
        if self.root_path is not None:
            body["root_path"] = self.root_path
        if self.schema is not None:
            body["schema"] = self.schema
        if self.serverless is not None:
            body["serverless"] = self.serverless
        if self.serverless_compute_id is not None:
            body["serverless_compute_id"] = self.serverless_compute_id
        if self.storage is not None:
            body["storage"] = self.storage
        if self.tags:
            body["tags"] = self.tags
        if self.target is not None:
            body["target"] = self.target
        if self.testing:
            body["testing"] = self.testing.as_dict()
        if self.trigger:
            body["trigger"] = self.trigger.as_dict()
        if self.usage_policy_id is not None:
            body["usage_policy_id"] = self.usage_policy_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.budget_policy_id is not None:
            body["budget_policy_id"] = self.budget_policy_id
        if self.catalog is not None:
            body["catalog"] = self.catalog
        if self.channel is not None:
            body["channel"] = self.channel
        if self.clusters:
            body["clusters"] = self.clusters
        if self.configuration:
            body["configuration"] = self.configuration
        if self.continuous is not None:
            body["continuous"] = self.continuous
        if self.deployment:
            body["deployment"] = self.deployment
        if self.development is not None:
            body["development"] = self.development
        if self.edition is not None:
            body["edition"] = self.edition
        if self.environment:
            body["environment"] = self.environment
        if self.event_log:
            body["event_log"] = self.event_log
        if self.filters:
            body["filters"] = self.filters
        if self.gateway_definition:
            body["gateway_definition"] = self.gateway_definition
        if self.id is not None:
            body["id"] = self.id
        if self.ingestion_definition:
            body["ingestion_definition"] = self.ingestion_definition
        if self.libraries:
            body["libraries"] = self.libraries
        if self.name is not None:
            body["name"] = self.name
        if self.notifications:
            body["notifications"] = self.notifications
        if self.parent_path is not None:
            body["parent_path"] = self.parent_path
        if self.photon is not None:
            body["photon"] = self.photon
        if self.restart_window:
            body["restart_window"] = self.restart_window
        if self.root_path is not None:
            body["root_path"] = self.root_path
        if self.schema is not None:
            body["schema"] = self.schema
        if self.serverless is not None:
            body["serverless"] = self.serverless
        if self.serverless_compute_id is not None:
            body["serverless_compute_id"] = self.serverless_compute_id
        if self.storage is not None:
            body["storage"] = self.storage
        if self.tags:
            body["tags"] = self.tags
        if self.target is not None:
            body["target"] = self.target
        if self.testing:
            body["testing"] = self.testing
        if self.trigger:
            body["trigger"] = self.trigger
        if self.usage_policy_id is not None:
            body["usage_policy_id"] = self.usage_policy_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineSpec:
        """Deserializes the PipelineSpec from a dictionary."""
        return cls(
            budget_policy_id=d.get("budget_policy_id", None),
            catalog=d.get("catalog", None),
            channel=d.get("channel", None),
            clusters=_repeated_dict(d, "clusters", PipelineCluster),
            configuration=d.get("configuration", None),
            continuous=d.get("continuous", None),
            deployment=_from_dict(d, "deployment", PipelineDeployment),
            development=d.get("development", None),
            edition=d.get("edition", None),
            environment=_from_dict(d, "environment", PipelinesEnvironment),
            event_log=_from_dict(d, "event_log", EventLogSpec),
            filters=_from_dict(d, "filters", Filters),
            gateway_definition=_from_dict(d, "gateway_definition", IngestionGatewayPipelineDefinition),
            id=d.get("id", None),
            ingestion_definition=_from_dict(d, "ingestion_definition", IngestionPipelineDefinition),
            libraries=_repeated_dict(d, "libraries", PipelineLibrary),
            name=d.get("name", None),
            notifications=_repeated_dict(d, "notifications", Notifications),
            parent_path=d.get("parent_path", None),
            photon=d.get("photon", None),
            restart_window=_from_dict(d, "restart_window", RestartWindow),
            root_path=d.get("root_path", None),
            schema=d.get("schema", None),
            serverless=d.get("serverless", None),
            serverless_compute_id=d.get("serverless_compute_id", None),
            storage=d.get("storage", None),
            tags=d.get("tags", None),
            target=d.get("target", None),
            testing=_from_dict(d, "testing", PipelineTesting),
            trigger=_from_dict(d, "trigger", PipelineTrigger),
            usage_policy_id=d.get("usage_policy_id", None),
        )


class PipelineState(Enum):
    """The pipeline state."""

    DELETED = "DELETED"
    DEPLOYING = "DEPLOYING"
    FAILED = "FAILED"
    IDLE = "IDLE"
    RECOVERING = "RECOVERING"
    RESETTING = "RESETTING"
    RUNNING = "RUNNING"
    STARTING = "STARTING"
    STOPPING = "STOPPING"


@dataclass
class PipelineStateInfo:
    cluster_id: Optional[str] = None
    """The unique identifier of the cluster running the pipeline."""

    creator_user_name: Optional[str] = None
    """The username of the pipeline creator."""

    health: Optional[PipelineStateInfoHealth] = None
    """The health of a pipeline."""

    latest_updates: Optional[List[UpdateStateInfo]] = None
    """Status of the latest updates for the pipeline. Ordered with the newest update first."""

    name: Optional[str] = None
    """The user-friendly name of the pipeline."""

    pipeline_id: Optional[str] = None
    """The unique identifier of the pipeline."""

    run_as_user_name: Optional[str] = None
    """The username that the pipeline runs as. This is a read only value derived from the pipeline
    owner."""

    state: Optional[PipelineState] = None
    """The current state of the pipeline."""

    def as_dict(self) -> dict:
        """Serializes the PipelineStateInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.cluster_id is not None:
            body["cluster_id"] = self.cluster_id
        if self.creator_user_name is not None:
            body["creator_user_name"] = self.creator_user_name
        if self.health is not None:
            body["health"] = self.health.value
        if self.latest_updates:
            body["latest_updates"] = [v.as_dict() for v in self.latest_updates]
        if self.name is not None:
            body["name"] = self.name
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.run_as_user_name is not None:
            body["run_as_user_name"] = self.run_as_user_name
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineStateInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.cluster_id is not None:
            body["cluster_id"] = self.cluster_id
        if self.creator_user_name is not None:
            body["creator_user_name"] = self.creator_user_name
        if self.health is not None:
            body["health"] = self.health
        if self.latest_updates:
            body["latest_updates"] = self.latest_updates
        if self.name is not None:
            body["name"] = self.name
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.run_as_user_name is not None:
            body["run_as_user_name"] = self.run_as_user_name
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineStateInfo:
        """Deserializes the PipelineStateInfo from a dictionary."""
        return cls(
            cluster_id=d.get("cluster_id", None),
            creator_user_name=d.get("creator_user_name", None),
            health=_enum(d, "health", PipelineStateInfoHealth),
            latest_updates=_repeated_dict(d, "latest_updates", UpdateStateInfo),
            name=d.get("name", None),
            pipeline_id=d.get("pipeline_id", None),
            run_as_user_name=d.get("run_as_user_name", None),
            state=_enum(d, "state", PipelineState),
        )


class PipelineStateInfoHealth(Enum):
    """The health of a pipeline."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"


@dataclass
class PipelineTestEnvironment:
    """The packages that a pipeline's tests need in addition to the pipeline's environment."""

    dependencies: Optional[List[str]] = None
    """A list of files that declare the packages the tests need, each an absolute path that starts with
    ``/Workspace/`` or ``/Volumes/``: a project folder, a wheel, or a requirements file after
    ``-r``, for example ``-r /Workspace/Users/someone@example.com/orders/requirements-test.txt``. A
    project folder can take ``--editable`` and an extra, for example ``--editable
    /Workspace/Users/someone@example.com/orders[test]``. Package names, such as ``faker==33.0``,
    URLs, and other pip options are rejected."""

    def as_dict(self) -> dict:
        """Serializes the PipelineTestEnvironment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dependencies:
            body["dependencies"] = [v for v in self.dependencies]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineTestEnvironment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dependencies:
            body["dependencies"] = self.dependencies
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineTestEnvironment:
        """Deserializes the PipelineTestEnvironment from a dictionary."""
        return cls(dependencies=d.get("dependencies", None))


@dataclass
class PipelineTestOptions:
    """Options for selecting the tests that a test-only update runs."""

    pytest_args: Optional[List[str]] = None
    """A list of arguments to pass to pytest, for example ``["-k", "backfill"]``. Only ``-k`` and
    ``-m`` are accepted, each followed by its value. Other arguments are rejected."""

    test_selection: Optional[List[str]] = None
    """A list of test files or folders to run, as absolute workspace paths inside the pipeline's test
    sources. A path outside the test sources is rejected. To run one test, append ``::`` and the
    test name to a file path, for example ``/Workspace/orders/tests/test_orders.py::test_backfill``.
    When empty, pytest collects tests from all declared test sources (still filtered by
    ``pytest_args`` if set). The list supports at most 200 entries, each up to 4096 characters."""

    def as_dict(self) -> dict:
        """Serializes the PipelineTestOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.pytest_args:
            body["pytest_args"] = [v for v in self.pytest_args]
        if self.test_selection:
            body["test_selection"] = [v for v in self.test_selection]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineTestOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.pytest_args:
            body["pytest_args"] = self.pytest_args
        if self.test_selection:
            body["test_selection"] = self.test_selection
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineTestOptions:
        """Deserializes the PipelineTestOptions from a dictionary."""
        return cls(pytest_args=d.get("pytest_args", None), test_selection=d.get("test_selection", None))


@dataclass
class PipelineTestSource:
    """A workspace location that holds pipeline tests."""

    glob: Optional[PathPattern] = None
    """An absolute workspace path to a ``.py`` test file, or to a folder followed by ``/**``."""

    def as_dict(self) -> dict:
        """Serializes the PipelineTestSource into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.glob:
            body["glob"] = self.glob.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineTestSource into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.glob:
            body["glob"] = self.glob
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineTestSource:
        """Deserializes the PipelineTestSource from a dictionary."""
        return cls(glob=_from_dict(d, "glob", PathPattern))


@dataclass
class PipelineTesting:
    """Test configuration for a pipeline."""

    environment: Optional[PipelineTestEnvironment] = None
    """Packages that only the tests need. Test-only updates install them in addition to the pipeline's
    ``environment``. Other updates do not."""

    sources: Optional[List[PipelineTestSource]] = None
    """The workspace files and folders that hold the pipeline's tests. They must not overlap the
    pipeline's ``libraries``."""

    def as_dict(self) -> dict:
        """Serializes the PipelineTesting into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.environment:
            body["environment"] = self.environment.as_dict()
        if self.sources:
            body["sources"] = [v.as_dict() for v in self.sources]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineTesting into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.environment:
            body["environment"] = self.environment
        if self.sources:
            body["sources"] = self.sources
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineTesting:
        """Deserializes the PipelineTesting from a dictionary."""
        return cls(
            environment=_from_dict(d, "environment", PipelineTestEnvironment),
            sources=_repeated_dict(d, "sources", PipelineTestSource),
        )


@dataclass
class PipelineTrigger:
    cron: Optional[CronTrigger] = None

    manual: Optional[ManualTrigger] = None

    def as_dict(self) -> dict:
        """Serializes the PipelineTrigger into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.cron:
            body["cron"] = self.cron.as_dict()
        if self.manual:
            body["manual"] = self.manual.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineTrigger into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.cron:
            body["cron"] = self.cron
        if self.manual:
            body["manual"] = self.manual
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineTrigger:
        """Deserializes the PipelineTrigger from a dictionary."""
        return cls(cron=_from_dict(d, "cron", CronTrigger), manual=_from_dict(d, "manual", ManualTrigger))


@dataclass
class PipelinesEnvironment:
    """The environment entity used to preserve serverless environment side panel, jobs' environment for
    non-notebook task, and SDP's environment for classic and serverless pipelines. In this minimal
    environment spec, only pip dependencies are supported."""

    dependencies: Optional[List[str]] = None
    """List of pip dependencies, as supported by the version of pip in this environment. Each
    dependency is a pip requirement file line
    https://pip.pypa.io/en/stable/reference/requirements-file-format/ Allowed dependency could be
    <requirement specifier>, <archive url/path>, <local project path>(WSFS or Volumes in
    Databricks), <vcs project url>"""

    environment_version: Optional[str] = None
    """The environment version of the serverless Python environment used to execute customer Python
    code. Each environment version includes a specific Python version and a curated set of
    pre-installed libraries with defined versions, providing a stable and reproducible execution
    environment.
    
    Databricks supports a three-year lifecycle for each environment version. For available versions
    and their included packages, see
    https://docs.databricks.com/aws/en/release-notes/serverless/environment-version/
    
    The value should be a string representing the environment version number, for example: ``"4"``."""

    def as_dict(self) -> dict:
        """Serializes the PipelinesEnvironment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dependencies:
            body["dependencies"] = [v for v in self.dependencies]
        if self.environment_version is not None:
            body["environment_version"] = self.environment_version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelinesEnvironment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dependencies:
            body["dependencies"] = self.dependencies
        if self.environment_version is not None:
            body["environment_version"] = self.environment_version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelinesEnvironment:
        """Deserializes the PipelinesEnvironment from a dictionary."""
        return cls(dependencies=d.get("dependencies", None), environment_version=d.get("environment_version", None))


@dataclass
class PostgresCatalogConfig:
    """PG-specific catalog-level configuration parameters"""

    slot_config: Optional[PostgresSlotConfig] = None
    """Optional. The Postgres slot configuration to use for logical replication"""

    def as_dict(self) -> dict:
        """Serializes the PostgresCatalogConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.slot_config:
            body["slot_config"] = self.slot_config.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PostgresCatalogConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.slot_config:
            body["slot_config"] = self.slot_config
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PostgresCatalogConfig:
        """Deserializes the PostgresCatalogConfig from a dictionary."""
        return cls(slot_config=_from_dict(d, "slot_config", PostgresSlotConfig))


@dataclass
class PostgresSlotConfig:
    """PostgresSlotConfig contains the configuration for a Postgres logical replication slot"""

    publication_name: Optional[str] = None
    """The name of the publication to use for the Postgres source"""

    slot_name: Optional[str] = None
    """The name of the logical replication slot to use for the Postgres source"""

    def as_dict(self) -> dict:
        """Serializes the PostgresSlotConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.publication_name is not None:
            body["publication_name"] = self.publication_name
        if self.slot_name is not None:
            body["slot_name"] = self.slot_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PostgresSlotConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.publication_name is not None:
            body["publication_name"] = self.publication_name
        if self.slot_name is not None:
            body["slot_name"] = self.slot_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PostgresSlotConfig:
        """Deserializes the PostgresSlotConfig from a dictionary."""
        return cls(publication_name=d.get("publication_name", None), slot_name=d.get("slot_name", None))


@dataclass
class ProtobufTransformerOptions:
    desc_file_path: Optional[str] = None
    """Required: path to the .desc file (dbfs:/... or /Volumes/...)."""

    message_name: Optional[str] = None
    """Required: fully-qualified message type name."""

    parse_mode: Optional[ParseMode] = None
    """(Optional) Parse mode for Protobuf data. Valid values: FAILFAST, PERMISSIVE. Defaults to
    PERMISSIVE."""

    recursive_fields_max_depth: Optional[int] = None
    """(Optional) Maximum expansion depth for recursive protobuf fields. Spark SQL does not natively
    support recursive types, so recursive fields are expanded up to this depth and truncated beyond
    it. Valid values: -1 (disallow recursive fields), 0 (drop), 1-10."""

    schema_registry: Optional[SchemaRegistryConfig] = None
    """(Optional) Schema registry to resolve the Protobuf schema at runtime instead of providing it via
    desc_file_path."""

    def as_dict(self) -> dict:
        """Serializes the ProtobufTransformerOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.desc_file_path is not None:
            body["desc_file_path"] = self.desc_file_path
        if self.message_name is not None:
            body["message_name"] = self.message_name
        if self.parse_mode is not None:
            body["parse_mode"] = self.parse_mode.value
        if self.recursive_fields_max_depth is not None:
            body["recursive_fields_max_depth"] = self.recursive_fields_max_depth
        if self.schema_registry:
            body["schema_registry"] = self.schema_registry.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ProtobufTransformerOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.desc_file_path is not None:
            body["desc_file_path"] = self.desc_file_path
        if self.message_name is not None:
            body["message_name"] = self.message_name
        if self.parse_mode is not None:
            body["parse_mode"] = self.parse_mode
        if self.recursive_fields_max_depth is not None:
            body["recursive_fields_max_depth"] = self.recursive_fields_max_depth
        if self.schema_registry:
            body["schema_registry"] = self.schema_registry
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ProtobufTransformerOptions:
        """Deserializes the ProtobufTransformerOptions from a dictionary."""
        return cls(
            desc_file_path=d.get("desc_file_path", None),
            message_name=d.get("message_name", None),
            parse_mode=_enum(d, "parse_mode", ParseMode),
            recursive_fields_max_depth=d.get("recursive_fields_max_depth", None),
            schema_registry=_from_dict(d, "schema_registry", SchemaRegistryConfig),
        )


class PublishingMode(Enum):
    """Enum representing the publishing mode of a pipeline."""

    DEFAULT_PUBLISHING_MODE = "DEFAULT_PUBLISHING_MODE"
    LEGACY_PUBLISHING_MODE = "LEGACY_PUBLISHING_MODE"


@dataclass
class RabbitmqOptions:
    """RabbitMQ specific options for ingestion. Performance tuning options (consumers_per_task,
    max_messages_per_fetch, etc.) are intentionally not exposed in the public API. The managed
    connector uses sensible defaults internally. These can be added later if user demand arises."""

    queue: str
    """(Required) RabbitMQ queue name to consume from."""

    def as_dict(self) -> dict:
        """Serializes the RabbitmqOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.queue is not None:
            body["queue"] = self.queue
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RabbitmqOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.queue is not None:
            body["queue"] = self.queue
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RabbitmqOptions:
        """Deserializes the RabbitmqOptions from a dictionary."""
        return cls(queue=d.get("queue", None))


@dataclass
class RedditAdsOptions:
    """Reddit Ads specific options for ingestion"""

    custom_report_options: Optional[RedditAdsOptionsRedditAdsCustomReportOptions] = None
    """(Optional) Custom report definition. When set, the table is treated as a user-defined Reddit Ads
    custom report. When unset, the table must match one of the connector's prebuilt sources."""

    lookback_window_days: Optional[int] = None
    """(Optional) Number of days to look back for report tables during incremental sync to capture
    late-arriving conversions and attribution data. If not specified, defaults to 30 days."""

    sync_start_date: Optional[str] = None
    """(Optional) Start date for the initial sync of report tables in YYYY-MM-DD format. This
    determines the earliest date from which to sync historical data. If not specified, defaults to 2
    years ago."""

    def as_dict(self) -> dict:
        """Serializes the RedditAdsOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.custom_report_options:
            body["custom_report_options"] = self.custom_report_options.as_dict()
        if self.lookback_window_days is not None:
            body["lookback_window_days"] = self.lookback_window_days
        if self.sync_start_date is not None:
            body["sync_start_date"] = self.sync_start_date
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RedditAdsOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.custom_report_options:
            body["custom_report_options"] = self.custom_report_options
        if self.lookback_window_days is not None:
            body["lookback_window_days"] = self.lookback_window_days
        if self.sync_start_date is not None:
            body["sync_start_date"] = self.sync_start_date
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RedditAdsOptions:
        """Deserializes the RedditAdsOptions from a dictionary."""
        return cls(
            custom_report_options=_from_dict(d, "custom_report_options", RedditAdsOptionsRedditAdsCustomReportOptions),
            lookback_window_days=d.get("lookback_window_days", None),
            sync_start_date=d.get("sync_start_date", None),
        )


@dataclass
class RedditAdsOptionsRedditAdsCustomReportOptions:
    """User-defined custom report for the Reddit Ads connector. Applies only to the custom_report table
    — prebuilt tables ignore this."""

    breakdowns: Optional[List[str]] = None
    """(Optional) Breakdown dimensions to group report data by. Examples: CAMPAIGN_ID, DATE, COUNTRY,
    REGION, AD_ID. Must include at least one time dimension (DATE or HOUR)."""

    fields: Optional[List[str]] = None
    """(Optional) Fields to include in the report (maps to the Reddit Ads API ``fields`` parameter).
    Examples: IMPRESSIONS, CLICKS, SPEND, CPC, CTR."""

    def as_dict(self) -> dict:
        """Serializes the RedditAdsOptionsRedditAdsCustomReportOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.breakdowns:
            body["breakdowns"] = [v for v in self.breakdowns]
        if self.fields:
            body["fields"] = [v for v in self.fields]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RedditAdsOptionsRedditAdsCustomReportOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.breakdowns:
            body["breakdowns"] = self.breakdowns
        if self.fields:
            body["fields"] = self.fields
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RedditAdsOptionsRedditAdsCustomReportOptions:
        """Deserializes the RedditAdsOptionsRedditAdsCustomReportOptions from a dictionary."""
        return cls(breakdowns=d.get("breakdowns", None), fields=d.get("fields", None))


class RepairAction(Enum):
    """Action to be executed for repairing a broken destination table."""

    RECONCILE_COMPLETE_SNAPSHOT = "RECONCILE_COMPLETE_SNAPSHOT"
    RECONCILE_COMPLETE_SNAPSHOT_AND_REPOSITION_CURSOR = "RECONCILE_COMPLETE_SNAPSHOT_AND_REPOSITION_CURSOR"
    REPOSITION_CURSOR = "REPOSITION_CURSOR"


@dataclass
class RepairRequest:
    """A repair request where every destination table in tables_to_repair is repaired using the same
    action defined by action and params."""

    action: RepairAction
    """Action to be executed for repairing a broken destination table."""

    reposition_cursor_params: Optional[RepositionCursorParams] = None
    """Params for the REPOSITION_CURSOR or RECONCILE_COMPLETE_SNAPSHOT_AND_REPOSITION_CURSOR action."""

    tables_to_repair: Optional[List[str]] = None
    """List of destination tables for repair, must be non-empty. Use the "*" wildcard to repair all
    tables. Use the same format as refresh_selection."""

    def as_dict(self) -> dict:
        """Serializes the RepairRequest into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.action is not None:
            body["action"] = self.action.value
        if self.reposition_cursor_params:
            body["reposition_cursor_params"] = self.reposition_cursor_params.as_dict()
        if self.tables_to_repair:
            body["tables_to_repair"] = [v for v in self.tables_to_repair]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RepairRequest into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.action is not None:
            body["action"] = self.action
        if self.reposition_cursor_params:
            body["reposition_cursor_params"] = self.reposition_cursor_params
        if self.tables_to_repair:
            body["tables_to_repair"] = self.tables_to_repair
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RepairRequest:
        """Deserializes the RepairRequest from a dictionary."""
        return cls(
            action=_enum(d, "action", RepairAction),
            reposition_cursor_params=_from_dict(d, "reposition_cursor_params", RepositionCursorParams),
            tables_to_repair=d.get("tables_to_repair", None),
        )


@dataclass
class ReplaceWhereOverride:
    """Specifies a replace_where predicate override for a replace where flow."""

    flow_name: Optional[str] = None
    """Name of the flow to apply this override to."""

    predicate_override: Optional[str] = None
    """SQL predicate string to use as replace_where condition. Example: ``date = '2024-10-10' AND city
    = 'xyz'``"""

    def as_dict(self) -> dict:
        """Serializes the ReplaceWhereOverride into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.flow_name is not None:
            body["flow_name"] = self.flow_name
        if self.predicate_override is not None:
            body["predicate_override"] = self.predicate_override
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ReplaceWhereOverride into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.flow_name is not None:
            body["flow_name"] = self.flow_name
        if self.predicate_override is not None:
            body["predicate_override"] = self.predicate_override
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ReplaceWhereOverride:
        """Deserializes the ReplaceWhereOverride from a dictionary."""
        return cls(flow_name=d.get("flow_name", None), predicate_override=d.get("predicate_override", None))


@dataclass
class ReportSpec:
    source_url: str
    """Required. Report URL in the source system."""

    destination_catalog: str
    """Required. Destination catalog to store table."""

    destination_schema: str
    """Required. Destination schema to store table."""

    destination_table: Optional[str] = None
    """Required. Destination table name. The pipeline fails if a table with that name already exists."""

    table_configuration: Optional[TableSpecificConfig] = None
    """Configuration settings to control the ingestion of tables. These settings override the
    table_configuration defined in the IngestionPipelineDefinition object."""

    def as_dict(self) -> dict:
        """Serializes the ReportSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.destination_catalog is not None:
            body["destination_catalog"] = self.destination_catalog
        if self.destination_schema is not None:
            body["destination_schema"] = self.destination_schema
        if self.destination_table is not None:
            body["destination_table"] = self.destination_table
        if self.source_url is not None:
            body["source_url"] = self.source_url
        if self.table_configuration:
            body["table_configuration"] = self.table_configuration.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ReportSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.destination_catalog is not None:
            body["destination_catalog"] = self.destination_catalog
        if self.destination_schema is not None:
            body["destination_schema"] = self.destination_schema
        if self.destination_table is not None:
            body["destination_table"] = self.destination_table
        if self.source_url is not None:
            body["source_url"] = self.source_url
        if self.table_configuration:
            body["table_configuration"] = self.table_configuration
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ReportSpec:
        """Deserializes the ReportSpec from a dictionary."""
        return cls(
            destination_catalog=d.get("destination_catalog", None),
            destination_schema=d.get("destination_schema", None),
            destination_table=d.get("destination_table", None),
            source_url=d.get("source_url", None),
            table_configuration=_from_dict(d, "table_configuration", TableSpecificConfig),
        )


@dataclass
class RepositionCursorParams:
    """Params required for the REPOSITION_CURSOR and RECONCILE_COMPLETE_SNAPSHOT_AND_REPOSITION_CURSOR
    action."""

    strategy: RepositionCursorParamsRepositionCursorStrategy
    """Strategy for choosing new CDC cursor after reposition."""

    def as_dict(self) -> dict:
        """Serializes the RepositionCursorParams into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.strategy is not None:
            body["strategy"] = self.strategy.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RepositionCursorParams into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.strategy is not None:
            body["strategy"] = self.strategy
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RepositionCursorParams:
        """Deserializes the RepositionCursorParams from a dictionary."""
        return cls(strategy=_enum(d, "strategy", RepositionCursorParamsRepositionCursorStrategy))


class RepositionCursorParamsRepositionCursorStrategy(Enum):
    """Strategy for choosing the new CDC cursor position."""

    LATEST_AVAILABLE = "LATEST_AVAILABLE"


@dataclass
class RestartWindow:
    start_hour: int
    """An integer between 0 and 23 denoting the start hour for the restart window in the 24-hour day.
    Continuous pipeline restart is triggered only within a five-hour window starting at this hour."""

    days_of_week: Optional[List[DayOfWeek]] = None
    """Days of week in which the restart is allowed to happen (within a five-hour window starting at
    start_hour). If not specified all days of the week will be used."""

    time_zone_id: Optional[str] = None
    """Time zone id of restart window. See
    https://docs.databricks.com/sql/language-manual/sql-ref-syntax-aux-conf-mgmt-set-timezone.html
    for details. If not specified, UTC will be used."""

    def as_dict(self) -> dict:
        """Serializes the RestartWindow into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.days_of_week:
            body["days_of_week"] = [v.value for v in self.days_of_week]
        if self.start_hour is not None:
            body["start_hour"] = self.start_hour
        if self.time_zone_id is not None:
            body["time_zone_id"] = self.time_zone_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RestartWindow into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.days_of_week:
            body["days_of_week"] = self.days_of_week
        if self.start_hour is not None:
            body["start_hour"] = self.start_hour
        if self.time_zone_id is not None:
            body["time_zone_id"] = self.time_zone_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RestartWindow:
        """Deserializes the RestartWindow from a dictionary."""
        return cls(
            days_of_week=_repeated_enum(d, "days_of_week", DayOfWeek),
            start_hour=d.get("start_hour", None),
            time_zone_id=d.get("time_zone_id", None),
        )


@dataclass
class RewindDatasetSpec:
    """Configuration for rewinding a specific dataset."""

    cascade: Optional[bool] = None
    """Whether to cascade the rewind to dependent datasets. Must be specified."""

    identifier: Optional[str] = None
    """The identifier of the dataset (e.g., "main.foo.tbl1")."""

    reset_checkpoints: Optional[bool] = None
    """Whether to reset checkpoints for this dataset."""

    def as_dict(self) -> dict:
        """Serializes the RewindDatasetSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.cascade is not None:
            body["cascade"] = self.cascade
        if self.identifier is not None:
            body["identifier"] = self.identifier
        if self.reset_checkpoints is not None:
            body["reset_checkpoints"] = self.reset_checkpoints
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RewindDatasetSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.cascade is not None:
            body["cascade"] = self.cascade
        if self.identifier is not None:
            body["identifier"] = self.identifier
        if self.reset_checkpoints is not None:
            body["reset_checkpoints"] = self.reset_checkpoints
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RewindDatasetSpec:
        """Deserializes the RewindDatasetSpec from a dictionary."""
        return cls(
            cascade=d.get("cascade", None),
            identifier=d.get("identifier", None),
            reset_checkpoints=d.get("reset_checkpoints", None),
        )


@dataclass
class RewindSpec:
    """Information about a rewind being requested for this pipeline or some of the datasets in it."""

    datasets: Optional[List[RewindDatasetSpec]] = None
    """List of datasets to rewind with specific configuration for each. When not specified, all
    datasets will be rewound with cascade = true and reset_checkpoints = true."""

    dry_run: Optional[bool] = None
    """If true, this is a dry run and we should emit the RewindSummary but not perform the rewind."""

    rewind_timestamp: Optional[str] = None
    """The base timestamp to rewind to. Exactly one of rewind_timestamp or rewind_point_id must be
    specified."""

    def as_dict(self) -> dict:
        """Serializes the RewindSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.datasets:
            body["datasets"] = [v.as_dict() for v in self.datasets]
        if self.dry_run is not None:
            body["dry_run"] = self.dry_run
        if self.rewind_timestamp is not None:
            body["rewind_timestamp"] = self.rewind_timestamp
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RewindSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.datasets:
            body["datasets"] = self.datasets
        if self.dry_run is not None:
            body["dry_run"] = self.dry_run
        if self.rewind_timestamp is not None:
            body["rewind_timestamp"] = self.rewind_timestamp
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RewindSpec:
        """Deserializes the RewindSpec from a dictionary."""
        return cls(
            datasets=_repeated_dict(d, "datasets", RewindDatasetSpec),
            dry_run=d.get("dry_run", None),
            rewind_timestamp=d.get("rewind_timestamp", None),
        )


@dataclass
class RunAs:
    """Write-only setting, available only in Create/Update calls. Specifies the user or service
    principal that the pipeline runs as. If not specified, the pipeline runs as the user who created
    the pipeline.

    Only ``user_name`` or ``service_principal_name`` can be specified. If both are specified, an
    error is thrown."""

    group_name: Optional[str] = None
    """Group name of an account group assigned to the workspace. When set, the pipeline runs as the
    group and the group's permissions are used for data access. Setting this field requires being a
    member of the group, or having the ``Assume`` permission on the group."""

    service_principal_name: Optional[str] = None
    """Application ID of an active service principal. Setting this field requires the
    ``servicePrincipal/user`` role."""

    user_name: Optional[str] = None
    """The email of an active workspace user. Users can only set this field to their own email."""

    def as_dict(self) -> dict:
        """Serializes the RunAs into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.group_name is not None:
            body["group_name"] = self.group_name
        if self.service_principal_name is not None:
            body["service_principal_name"] = self.service_principal_name
        if self.user_name is not None:
            body["user_name"] = self.user_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RunAs into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.group_name is not None:
            body["group_name"] = self.group_name
        if self.service_principal_name is not None:
            body["service_principal_name"] = self.service_principal_name
        if self.user_name is not None:
            body["user_name"] = self.user_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RunAs:
        """Deserializes the RunAs from a dictionary."""
        return cls(
            group_name=d.get("group_name", None),
            service_principal_name=d.get("service_principal_name", None),
            user_name=d.get("user_name", None),
        )


@dataclass
class SchemaRegistryConfig:
    confluent_options: Optional[ConfluentSchemaRegistryOptions] = None
    """Required: Confluent-compatible schema registry options."""

    connection_name: Optional[str] = None
    """(Optional) UC connection for registry authentication. Specify if different from the top-level
    source connection."""

    protobuf_message_name: Optional[str] = None
    """(Optional, Protobuf only) Selects a specific message from a schema that defines multiple
    Protobuf messages. Simple ("Location") or fully-qualified ("com.example.protos.Location").
    Defaults to the first message."""

    def as_dict(self) -> dict:
        """Serializes the SchemaRegistryConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.confluent_options:
            body["confluent_options"] = self.confluent_options.as_dict()
        if self.connection_name is not None:
            body["connection_name"] = self.connection_name
        if self.protobuf_message_name is not None:
            body["protobuf_message_name"] = self.protobuf_message_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SchemaRegistryConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.confluent_options:
            body["confluent_options"] = self.confluent_options
        if self.connection_name is not None:
            body["connection_name"] = self.connection_name
        if self.protobuf_message_name is not None:
            body["protobuf_message_name"] = self.protobuf_message_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SchemaRegistryConfig:
        """Deserializes the SchemaRegistryConfig from a dictionary."""
        return cls(
            confluent_options=_from_dict(d, "confluent_options", ConfluentSchemaRegistryOptions),
            connection_name=d.get("connection_name", None),
            protobuf_message_name=d.get("protobuf_message_name", None),
        )


@dataclass
class SchemaSpec:
    destination_catalog: str
    """Required. Destination catalog to store tables."""

    destination_schema: str
    """Required. Destination schema to store tables in. Tables with the same name as the source tables
    are created in this destination schema. The pipeline fails if a table with the same name already
    exists."""

    connector_options: Optional[ConnectorOptions] = None
    """(Optional) Source Specific Connector Options"""

    fanout_options: Optional[IngestionPipelineDefinitionFanoutOptions] = None
    """Fanout options for multi-table routing from streaming sources. When set, records are routed to
    destination tables based on a per-record routing key. The key value becomes the table name:
    {destination_catalog}.{destination_schema}.{key_value}."""

    source_catalog: Optional[str] = None
    """The source catalog name. Might be optional depending on the type of source."""

    source_schema: Optional[str] = None
    """Schema name in the source database. Optional: some source types (for example streaming or
    message-bus connectors) do not use it, so it may be absent from a pipeline's definition. Clients
    that assume it is always present should handle its absence."""

    table_configuration: Optional[TableSpecificConfig] = None
    """Configuration settings to control the ingestion of tables. These settings are applied to all
    tables in this schema and override the table_configuration defined in the
    IngestionPipelineDefinition object."""

    def as_dict(self) -> dict:
        """Serializes the SchemaSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.connector_options:
            body["connector_options"] = self.connector_options.as_dict()
        if self.destination_catalog is not None:
            body["destination_catalog"] = self.destination_catalog
        if self.destination_schema is not None:
            body["destination_schema"] = self.destination_schema
        if self.fanout_options:
            body["fanout_options"] = self.fanout_options.as_dict()
        if self.source_catalog is not None:
            body["source_catalog"] = self.source_catalog
        if self.source_schema is not None:
            body["source_schema"] = self.source_schema
        if self.table_configuration:
            body["table_configuration"] = self.table_configuration.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SchemaSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.connector_options:
            body["connector_options"] = self.connector_options
        if self.destination_catalog is not None:
            body["destination_catalog"] = self.destination_catalog
        if self.destination_schema is not None:
            body["destination_schema"] = self.destination_schema
        if self.fanout_options:
            body["fanout_options"] = self.fanout_options
        if self.source_catalog is not None:
            body["source_catalog"] = self.source_catalog
        if self.source_schema is not None:
            body["source_schema"] = self.source_schema
        if self.table_configuration:
            body["table_configuration"] = self.table_configuration
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SchemaSpec:
        """Deserializes the SchemaSpec from a dictionary."""
        return cls(
            connector_options=_from_dict(d, "connector_options", ConnectorOptions),
            destination_catalog=d.get("destination_catalog", None),
            destination_schema=d.get("destination_schema", None),
            fanout_options=_from_dict(d, "fanout_options", IngestionPipelineDefinitionFanoutOptions),
            source_catalog=d.get("source_catalog", None),
            source_schema=d.get("source_schema", None),
            table_configuration=_from_dict(d, "table_configuration", TableSpecificConfig),
        )


@dataclass
class Sequencing:
    control_plane_seq_no: Optional[int] = None
    """A sequence number, unique and increasing per pipeline."""

    data_plane_id: Optional[DataPlaneId] = None
    """the ID assigned by the data plane."""

    def as_dict(self) -> dict:
        """Serializes the Sequencing into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.control_plane_seq_no is not None:
            body["control_plane_seq_no"] = self.control_plane_seq_no
        if self.data_plane_id:
            body["data_plane_id"] = self.data_plane_id.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Sequencing into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.control_plane_seq_no is not None:
            body["control_plane_seq_no"] = self.control_plane_seq_no
        if self.data_plane_id:
            body["data_plane_id"] = self.data_plane_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Sequencing:
        """Deserializes the Sequencing from a dictionary."""
        return cls(
            control_plane_seq_no=_int64(d, "control_plane_seq_no"),
            data_plane_id=_from_dict(d, "data_plane_id", DataPlaneId),
        )


@dataclass
class SerializedException:
    class_name: Optional[str] = None
    """Runtime class of the exception"""

    message: Optional[str] = None
    """Exception message"""

    stack: Optional[List[StackFrame]] = None
    """Stack trace consisting of a list of stack frames"""

    def as_dict(self) -> dict:
        """Serializes the SerializedException into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.class_name is not None:
            body["class_name"] = self.class_name
        if self.message is not None:
            body["message"] = self.message
        if self.stack:
            body["stack"] = [v.as_dict() for v in self.stack]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SerializedException into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.class_name is not None:
            body["class_name"] = self.class_name
        if self.message is not None:
            body["message"] = self.message
        if self.stack:
            body["stack"] = self.stack
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SerializedException:
        """Deserializes the SerializedException from a dictionary."""
        return cls(
            class_name=d.get("class_name", None),
            message=d.get("message", None),
            stack=_repeated_dict(d, "stack", StackFrame),
        )


@dataclass
class SharepointOptions:
    entity_type: Optional[SharepointOptionsSharepointEntityType] = None
    """(Optional) The type of SharePoint entity to ingest. If not specified, defaults to FILE."""

    file_ingestion_options: Optional[FileIngestionOptions] = None
    """(Optional) File ingestion options for processing files."""

    url: Optional[str] = None
    """Required. The SharePoint URL."""

    def as_dict(self) -> dict:
        """Serializes the SharepointOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.entity_type is not None:
            body["entity_type"] = self.entity_type.value
        if self.file_ingestion_options:
            body["file_ingestion_options"] = self.file_ingestion_options.as_dict()
        if self.url is not None:
            body["url"] = self.url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SharepointOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.entity_type is not None:
            body["entity_type"] = self.entity_type
        if self.file_ingestion_options:
            body["file_ingestion_options"] = self.file_ingestion_options
        if self.url is not None:
            body["url"] = self.url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SharepointOptions:
        """Deserializes the SharepointOptions from a dictionary."""
        return cls(
            entity_type=_enum(d, "entity_type", SharepointOptionsSharepointEntityType),
            file_ingestion_options=_from_dict(d, "file_ingestion_options", FileIngestionOptions),
            url=d.get("url", None),
        )


class SharepointOptionsSharepointEntityType(Enum):
    FILE = "FILE"
    FILE_METADATA = "FILE_METADATA"
    LIST = "LIST"
    PERMISSION = "PERMISSION"


@dataclass
class Sink:
    """A sink defined by the pipeline."""

    format: Optional[str] = None
    """The format of the sink, e.g. "delta" or "kafka"."""

    input_flows: Optional[List[str]] = None
    """The flows that write to this sink."""

    def as_dict(self) -> dict:
        """Serializes the Sink into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.format is not None:
            body["format"] = self.format
        if self.input_flows:
            body["input_flows"] = [v for v in self.input_flows]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Sink into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.format is not None:
            body["format"] = self.format
        if self.input_flows:
            body["input_flows"] = self.input_flows
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Sink:
        """Deserializes the Sink from a dictionary."""
        return cls(format=d.get("format", None), input_flows=d.get("input_flows", None))


@dataclass
class SmartsheetOptions:
    """Smartsheet specific options for ingestion"""

    enforce_schema: Optional[bool] = None
    """(Optional) When true, maps each column to its Smartsheet-declared type (Text/Number/Date/
    Checkbox/etc.). Cells that do not conform to the declared type are set to NULL. When false, all
    columns land as STRING. Use false for sheets with irregular data or columns that frequently
    violate their own declared type. If not specified, defaults to true."""

    def as_dict(self) -> dict:
        """Serializes the SmartsheetOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.enforce_schema is not None:
            body["enforce_schema"] = self.enforce_schema
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SmartsheetOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.enforce_schema is not None:
            body["enforce_schema"] = self.enforce_schema
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SmartsheetOptions:
        """Deserializes the SmartsheetOptions from a dictionary."""
        return cls(enforce_schema=d.get("enforce_schema", None))


@dataclass
class SourceCatalogConfig:
    """SourceCatalogConfig contains catalog-level custom configuration parameters for each source"""

    postgres: Optional[PostgresCatalogConfig] = None
    """Postgres-specific catalog-level configuration parameters"""

    source_catalog: Optional[str] = None
    """Source catalog name"""

    def as_dict(self) -> dict:
        """Serializes the SourceCatalogConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.postgres:
            body["postgres"] = self.postgres.as_dict()
        if self.source_catalog is not None:
            body["source_catalog"] = self.source_catalog
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SourceCatalogConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.postgres:
            body["postgres"] = self.postgres
        if self.source_catalog is not None:
            body["source_catalog"] = self.source_catalog
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SourceCatalogConfig:
        """Deserializes the SourceCatalogConfig from a dictionary."""
        return cls(
            postgres=_from_dict(d, "postgres", PostgresCatalogConfig), source_catalog=d.get("source_catalog", None)
        )


@dataclass
class SourceConfig:
    api_source_connector_config: Optional[ApiSourceConnectorConfig] = None
    """Connector-specific top-level configuration for API Source connectors."""

    catalog: Optional[SourceCatalogConfig] = None
    """Catalog-level source configuration parameters"""

    google_ads_config: Optional[GoogleAdsConfig] = None
    """Pipeline-level Google Ads configuration, such as the manager account used to list customer
    accounts during source selection. Object-level google_ads_options override it."""

    def as_dict(self) -> dict:
        """Serializes the SourceConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.api_source_connector_config:
            body["api_source_connector_config"] = self.api_source_connector_config.as_dict()
        if self.catalog:
            body["catalog"] = self.catalog.as_dict()
        if self.google_ads_config:
            body["google_ads_config"] = self.google_ads_config.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SourceConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.api_source_connector_config:
            body["api_source_connector_config"] = self.api_source_connector_config
        if self.catalog:
            body["catalog"] = self.catalog
        if self.google_ads_config:
            body["google_ads_config"] = self.google_ads_config
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SourceConfig:
        """Deserializes the SourceConfig from a dictionary."""
        return cls(
            api_source_connector_config=_from_dict(d, "api_source_connector_config", ApiSourceConnectorConfig),
            catalog=_from_dict(d, "catalog", SourceCatalogConfig),
            google_ads_config=_from_dict(d, "google_ads_config", GoogleAdsConfig),
        )


@dataclass
class StackFrame:
    declaring_class: Optional[str] = None
    """Class from which the method call originated"""

    file_name: Optional[str] = None
    """File where the method is defined"""

    line_number: Optional[int] = None
    """Line from which the method was called"""

    method_name: Optional[str] = None
    """Name of the method which was called"""

    def as_dict(self) -> dict:
        """Serializes the StackFrame into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.declaring_class is not None:
            body["declaring_class"] = self.declaring_class
        if self.file_name is not None:
            body["file_name"] = self.file_name
        if self.line_number is not None:
            body["line_number"] = self.line_number
        if self.method_name is not None:
            body["method_name"] = self.method_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StackFrame into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.declaring_class is not None:
            body["declaring_class"] = self.declaring_class
        if self.file_name is not None:
            body["file_name"] = self.file_name
        if self.line_number is not None:
            body["line_number"] = self.line_number
        if self.method_name is not None:
            body["method_name"] = self.method_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StackFrame:
        """Deserializes the StackFrame from a dictionary."""
        return cls(
            declaring_class=d.get("declaring_class", None),
            file_name=d.get("file_name", None),
            line_number=d.get("line_number", None),
            method_name=d.get("method_name", None),
        )


class StartUpdateCause(Enum):
    """What triggered this update."""

    API_CALL = "API_CALL"
    INFRASTRUCTURE_MAINTENANCE = "INFRASTRUCTURE_MAINTENANCE"
    JOB_TASK = "JOB_TASK"
    RETRY_ON_FAILURE = "RETRY_ON_FAILURE"
    SCHEMA_CHANGE = "SCHEMA_CHANGE"
    SERVICE_UPGRADE = "SERVICE_UPGRADE"
    USER_ACTION = "USER_ACTION"


@dataclass
class StartUpdateResponse:
    update_id: Optional[str] = None
    """The ID of the update that was started."""

    def as_dict(self) -> dict:
        """Serializes the StartUpdateResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.update_id is not None:
            body["update_id"] = self.update_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StartUpdateResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.update_id is not None:
            body["update_id"] = self.update_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StartUpdateResponse:
        """Deserializes the StartUpdateResponse from a dictionary."""
        return cls(update_id=d.get("update_id", None))


@dataclass
class StopPipelineResponse:
    def as_dict(self) -> dict:
        """Serializes the StopPipelineResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StopPipelineResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StopPipelineResponse:
        """Deserializes the StopPipelineResponse from a dictionary."""
        return cls()


@dataclass
class TableSpec:
    destination_catalog: str
    """Required. Destination catalog to store table."""

    destination_schema: str
    """Required. Destination schema to store table."""

    connector_options: Optional[ConnectorOptions] = None
    """(Optional) Source Specific Connector Options"""

    destination_table: Optional[str] = None
    """Optional. Destination table name. The pipeline fails if a table with that name already exists.
    If not set, the source table name is used."""

    source_catalog: Optional[str] = None
    """Source catalog name. Might be optional depending on the type of source."""

    source_schema: Optional[str] = None
    """Schema name in the source database. Might be optional depending on the type of source."""

    source_table: Optional[str] = None
    """Table name in the source database. Optional: some source types (for example streaming or
    message-bus connectors) do not use it, so it may be absent from a pipeline's definition. Clients
    that assume it is always present should handle its absence."""

    table_configuration: Optional[TableSpecificConfig] = None
    """Configuration settings to control the ingestion of tables. These settings override the
    table_configuration defined in the IngestionPipelineDefinition object and the SchemaSpec."""

    def as_dict(self) -> dict:
        """Serializes the TableSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.connector_options:
            body["connector_options"] = self.connector_options.as_dict()
        if self.destination_catalog is not None:
            body["destination_catalog"] = self.destination_catalog
        if self.destination_schema is not None:
            body["destination_schema"] = self.destination_schema
        if self.destination_table is not None:
            body["destination_table"] = self.destination_table
        if self.source_catalog is not None:
            body["source_catalog"] = self.source_catalog
        if self.source_schema is not None:
            body["source_schema"] = self.source_schema
        if self.source_table is not None:
            body["source_table"] = self.source_table
        if self.table_configuration:
            body["table_configuration"] = self.table_configuration.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TableSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.connector_options:
            body["connector_options"] = self.connector_options
        if self.destination_catalog is not None:
            body["destination_catalog"] = self.destination_catalog
        if self.destination_schema is not None:
            body["destination_schema"] = self.destination_schema
        if self.destination_table is not None:
            body["destination_table"] = self.destination_table
        if self.source_catalog is not None:
            body["source_catalog"] = self.source_catalog
        if self.source_schema is not None:
            body["source_schema"] = self.source_schema
        if self.source_table is not None:
            body["source_table"] = self.source_table
        if self.table_configuration:
            body["table_configuration"] = self.table_configuration
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TableSpec:
        """Deserializes the TableSpec from a dictionary."""
        return cls(
            connector_options=_from_dict(d, "connector_options", ConnectorOptions),
            destination_catalog=d.get("destination_catalog", None),
            destination_schema=d.get("destination_schema", None),
            destination_table=d.get("destination_table", None),
            source_catalog=d.get("source_catalog", None),
            source_schema=d.get("source_schema", None),
            source_table=d.get("source_table", None),
            table_configuration=_from_dict(d, "table_configuration", TableSpecificConfig),
        )


@dataclass
class TableSpecificConfig:
    auto_full_refresh_policy: Optional[AutoFullRefreshPolicy] = None
    """(Optional, Mutable) Policy for auto full refresh, if enabled pipeline will automatically try to
    fix issues by doing a full refresh on the table in the retry run. auto_full_refresh_policy in
    table configuration will override the above level auto_full_refresh_policy. For example, {
    "auto_full_refresh_policy": { "enabled": true, "min_interval_hours": 23, } } If unspecified,
    auto full refresh is disabled."""

    clustering_columns: Optional[List[str]] = None
    """List of column names to use for clustering the destination table. When specified, the
    destination Delta table will be clustered by these columns. This can improve query performance
    when filtering on these columns. Note: clustering_columns in table specific configuration will
    override the pipeline definition. Note: we can only provide enable_auto_clustering or
    clustering_columns, added as separate fields as we cannot have repeated field in oneof."""

    enable_auto_clustering: Optional[bool] = None
    """Whether to enable auto clustering on the destination table. When enabled, Delta will
    automatically optimize the data layout based on the clustering columns for improved query
    performance. Note: enable_auto_clustering in table specific configuration will override the
    pipeline definition. Note: we can only provide enable_auto_clustering or clustering_columns,
    added as separate fields as we cannot have repeated field in oneof."""

    exclude_columns: Optional[List[str]] = None
    """A list of column names to be excluded for the ingestion. When not specified, include_columns
    fully controls what columns to be ingested. When specified, all other columns including future
    ones will be automatically included for ingestion. This field in mutually exclusive with
    ``include_columns``."""

    include_columns: Optional[List[str]] = None
    """A list of column names to be included for the ingestion. When not specified, all columns except
    ones in exclude_columns will be included. Future columns will be automatically included. When
    specified, all other future columns will be automatically excluded from ingestion. This field in
    mutually exclusive with ``exclude_columns``."""

    primary_keys: Optional[List[str]] = None
    """The primary key of the table used to apply changes."""

    query_based_connector_config: Optional[IngestionPipelineDefinitionTableSpecificConfigQueryBasedConnectorConfig] = (
        None
    )

    row_filter: Optional[str] = None
    """(Optional, Immutable) The row filter condition to be applied to the table. It must not contain
    the WHERE keyword, only the actual filter condition. It must be in DBSQL format."""

    salesforce_include_formula_fields: Optional[bool] = None
    """If true, formula fields defined in the table are included in the ingestion. This setting is only
    valid for the Salesforce connector"""

    scd_type: Optional[TableSpecificConfigScdType] = None

    sequence_by: Optional[List[str]] = None
    """The column names specifying the logical order of events in the source data. Spark Declarative
    Pipelines uses this sequencing to handle change events that arrive out of order."""

    source_metadata_column: Optional[str] = None
    """(Optional) Name of the struct column added to each ingested record to hold per row source
    metadata."""

    table_properties: Optional[Dict[str, str]] = None
    """Table properties to set on the destination table. These are key-value pairs that configure
    various Delta table behaviors or any user defined properties. Example:
    {"delta.feature.variantType": "supported", "delta.enableTypeWidening": "true"} Note:
    table_properties in table specific configuration will override the table_properties of the
    pipeline definition."""

    workday_report_parameters: Optional[IngestionPipelineDefinitionWorkdayReportParameters] = None
    """(Optional) Additional custom parameters for Workday Report"""

    def as_dict(self) -> dict:
        """Serializes the TableSpecificConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.auto_full_refresh_policy:
            body["auto_full_refresh_policy"] = self.auto_full_refresh_policy.as_dict()
        if self.clustering_columns:
            body["clustering_columns"] = [v for v in self.clustering_columns]
        if self.enable_auto_clustering is not None:
            body["enable_auto_clustering"] = self.enable_auto_clustering
        if self.exclude_columns:
            body["exclude_columns"] = [v for v in self.exclude_columns]
        if self.include_columns:
            body["include_columns"] = [v for v in self.include_columns]
        if self.primary_keys:
            body["primary_keys"] = [v for v in self.primary_keys]
        if self.query_based_connector_config:
            body["query_based_connector_config"] = self.query_based_connector_config.as_dict()
        if self.row_filter is not None:
            body["row_filter"] = self.row_filter
        if self.salesforce_include_formula_fields is not None:
            body["salesforce_include_formula_fields"] = self.salesforce_include_formula_fields
        if self.scd_type is not None:
            body["scd_type"] = self.scd_type.value
        if self.sequence_by:
            body["sequence_by"] = [v for v in self.sequence_by]
        if self.source_metadata_column is not None:
            body["source_metadata_column"] = self.source_metadata_column
        if self.table_properties:
            body["table_properties"] = self.table_properties
        if self.workday_report_parameters:
            body["workday_report_parameters"] = self.workday_report_parameters.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TableSpecificConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.auto_full_refresh_policy:
            body["auto_full_refresh_policy"] = self.auto_full_refresh_policy
        if self.clustering_columns:
            body["clustering_columns"] = self.clustering_columns
        if self.enable_auto_clustering is not None:
            body["enable_auto_clustering"] = self.enable_auto_clustering
        if self.exclude_columns:
            body["exclude_columns"] = self.exclude_columns
        if self.include_columns:
            body["include_columns"] = self.include_columns
        if self.primary_keys:
            body["primary_keys"] = self.primary_keys
        if self.query_based_connector_config:
            body["query_based_connector_config"] = self.query_based_connector_config
        if self.row_filter is not None:
            body["row_filter"] = self.row_filter
        if self.salesforce_include_formula_fields is not None:
            body["salesforce_include_formula_fields"] = self.salesforce_include_formula_fields
        if self.scd_type is not None:
            body["scd_type"] = self.scd_type
        if self.sequence_by:
            body["sequence_by"] = self.sequence_by
        if self.source_metadata_column is not None:
            body["source_metadata_column"] = self.source_metadata_column
        if self.table_properties:
            body["table_properties"] = self.table_properties
        if self.workday_report_parameters:
            body["workday_report_parameters"] = self.workday_report_parameters
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TableSpecificConfig:
        """Deserializes the TableSpecificConfig from a dictionary."""
        return cls(
            auto_full_refresh_policy=_from_dict(d, "auto_full_refresh_policy", AutoFullRefreshPolicy),
            clustering_columns=d.get("clustering_columns", None),
            enable_auto_clustering=d.get("enable_auto_clustering", None),
            exclude_columns=d.get("exclude_columns", None),
            include_columns=d.get("include_columns", None),
            primary_keys=d.get("primary_keys", None),
            query_based_connector_config=_from_dict(
                d,
                "query_based_connector_config",
                IngestionPipelineDefinitionTableSpecificConfigQueryBasedConnectorConfig,
            ),
            row_filter=d.get("row_filter", None),
            salesforce_include_formula_fields=d.get("salesforce_include_formula_fields", None),
            scd_type=_enum(d, "scd_type", TableSpecificConfigScdType),
            sequence_by=d.get("sequence_by", None),
            source_metadata_column=d.get("source_metadata_column", None),
            table_properties=d.get("table_properties", None),
            workday_report_parameters=_from_dict(
                d, "workday_report_parameters", IngestionPipelineDefinitionWorkdayReportParameters
            ),
        )


class TableSpecificConfigScdType(Enum):
    """The SCD type to use to ingest the table."""

    APPEND_ONLY = "APPEND_ONLY"
    SCD_TYPE_1 = "SCD_TYPE_1"
    SCD_TYPE_2 = "SCD_TYPE_2"


@dataclass
class TikTokAdsOptions:
    """TikTok Ads specific options for ingestion"""

    custom_report_options: Optional[TikTokAdsOptionsTikTokAdsCustomReportOptions] = None
    """(Optional) Custom report definition. When set, the table is treated as a user-defined TikTok Ads
    custom report: the connector synthesizes a report request from the dimensions, metrics, report
    type, and data level specified here. Supersedes the deprecated top-level
    dimensions/metrics/report_type/ data_level/query_lifetime fields above."""

    data_level: Optional[TikTokAdsOptionsTikTokDataLevel] = None
    """Deprecated. Use custom_report_options.data_level instead."""

    dimensions: Optional[List[str]] = None
    """Deprecated. Use custom_report_options.dimensions instead."""

    lookback_window_days: Optional[int] = None
    """(Optional) Number of days to look back for report tables during incremental sync to capture
    late-arriving conversions and attribution data."""

    metrics: Optional[List[str]] = None
    """Deprecated. Use custom_report_options.metrics instead."""

    query_lifetime: Optional[bool] = None
    """Deprecated. Use custom_report_options.query_lifetime instead."""

    report_type: Optional[TikTokAdsOptionsTikTokReportType] = None
    """Deprecated. Use custom_report_options.report_type instead."""

    sync_start_date: Optional[str] = None
    """(Optional) Start date for the initial sync of report tables in YYYY-MM-DD format. This
    determines the earliest date from which to sync historical data."""

    def as_dict(self) -> dict:
        """Serializes the TikTokAdsOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.custom_report_options:
            body["custom_report_options"] = self.custom_report_options.as_dict()
        if self.data_level is not None:
            body["data_level"] = self.data_level.value
        if self.dimensions:
            body["dimensions"] = [v for v in self.dimensions]
        if self.lookback_window_days is not None:
            body["lookback_window_days"] = self.lookback_window_days
        if self.metrics:
            body["metrics"] = [v for v in self.metrics]
        if self.query_lifetime is not None:
            body["query_lifetime"] = self.query_lifetime
        if self.report_type is not None:
            body["report_type"] = self.report_type.value
        if self.sync_start_date is not None:
            body["sync_start_date"] = self.sync_start_date
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TikTokAdsOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.custom_report_options:
            body["custom_report_options"] = self.custom_report_options
        if self.data_level is not None:
            body["data_level"] = self.data_level
        if self.dimensions:
            body["dimensions"] = self.dimensions
        if self.lookback_window_days is not None:
            body["lookback_window_days"] = self.lookback_window_days
        if self.metrics:
            body["metrics"] = self.metrics
        if self.query_lifetime is not None:
            body["query_lifetime"] = self.query_lifetime
        if self.report_type is not None:
            body["report_type"] = self.report_type
        if self.sync_start_date is not None:
            body["sync_start_date"] = self.sync_start_date
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TikTokAdsOptions:
        """Deserializes the TikTokAdsOptions from a dictionary."""
        return cls(
            custom_report_options=_from_dict(d, "custom_report_options", TikTokAdsOptionsTikTokAdsCustomReportOptions),
            data_level=_enum(d, "data_level", TikTokAdsOptionsTikTokDataLevel),
            dimensions=d.get("dimensions", None),
            lookback_window_days=d.get("lookback_window_days", None),
            metrics=d.get("metrics", None),
            query_lifetime=d.get("query_lifetime", None),
            report_type=_enum(d, "report_type", TikTokAdsOptionsTikTokReportType),
            sync_start_date=d.get("sync_start_date", None),
        )


@dataclass
class TikTokAdsOptionsTikTokAdsCustomReportOptions:
    """User-defined custom report for the TikTok Ads connector. Groups the dimensions + metrics +
    report type + data level that define a TikTok Ads custom report request."""

    data_level: Optional[TikTokAdsOptionsTikTokDataLevel] = None
    """(Optional) Data level for the report. If not specified, defaults to AUCTION_CAMPAIGN."""

    dimensions: Optional[List[str]] = None
    """(Optional) Dimensions to include in the report (e.g. "campaign_id", "adgroup_id", "ad_id",
    "stat_time_day", "stat_time_hour")."""

    metrics: Optional[List[str]] = None
    """(Optional) Metrics to include in the report (e.g. "spend", "impressions", "clicks",
    "conversion", "cpc")."""

    query_lifetime: Optional[bool] = None
    """(Optional) Whether to request lifetime metrics (all-time aggregated data). When true, the report
    returns all-time data. If not specified, defaults to false."""

    report_type: Optional[TikTokAdsOptionsTikTokReportType] = None
    """(Optional) Report type for the TikTok Ads API. If not specified, defaults to BASIC."""

    def as_dict(self) -> dict:
        """Serializes the TikTokAdsOptionsTikTokAdsCustomReportOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.data_level is not None:
            body["data_level"] = self.data_level.value
        if self.dimensions:
            body["dimensions"] = [v for v in self.dimensions]
        if self.metrics:
            body["metrics"] = [v for v in self.metrics]
        if self.query_lifetime is not None:
            body["query_lifetime"] = self.query_lifetime
        if self.report_type is not None:
            body["report_type"] = self.report_type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TikTokAdsOptionsTikTokAdsCustomReportOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.data_level is not None:
            body["data_level"] = self.data_level
        if self.dimensions:
            body["dimensions"] = self.dimensions
        if self.metrics:
            body["metrics"] = self.metrics
        if self.query_lifetime is not None:
            body["query_lifetime"] = self.query_lifetime
        if self.report_type is not None:
            body["report_type"] = self.report_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TikTokAdsOptionsTikTokAdsCustomReportOptions:
        """Deserializes the TikTokAdsOptionsTikTokAdsCustomReportOptions from a dictionary."""
        return cls(
            data_level=_enum(d, "data_level", TikTokAdsOptionsTikTokDataLevel),
            dimensions=d.get("dimensions", None),
            metrics=d.get("metrics", None),
            query_lifetime=d.get("query_lifetime", None),
            report_type=_enum(d, "report_type", TikTokAdsOptionsTikTokReportType),
        )


class TikTokAdsOptionsTikTokDataLevel(Enum):
    """Data level for TikTok Ads report aggregation."""

    AUCTION_AD = "AUCTION_AD"
    AUCTION_ADGROUP = "AUCTION_ADGROUP"
    AUCTION_ADVERTISER = "AUCTION_ADVERTISER"
    AUCTION_CAMPAIGN = "AUCTION_CAMPAIGN"


class TikTokAdsOptionsTikTokReportType(Enum):
    """Report type for TikTok Ads API."""

    AUDIENCE = "AUDIENCE"
    BASIC = "BASIC"
    BUSINESS_CENTER = "BUSINESS_CENTER"
    DSA = "DSA"
    GMV_MAX = "GMV_MAX"
    PLAYABLE_AD = "PLAYABLE_AD"


@dataclass
class Transformer:
    """One step that transforms a column: either decodes data into structured data (``format``) or
    reshapes an already-decoded column (``operation``)."""

    avro_options: Optional[AvroTransformerOptions] = None

    format: Optional[TransformerFormat] = None
    """The format to decode the input column from."""

    input_column: Optional[str] = None
    """Optional input column to transform. When set, the transformer reads from this column instead of
    the default source column."""

    json_options: Optional[JsonTransformerOptions] = None

    output_column: Optional[str] = None
    """Optional output column name. When set, the transformed result is written to this column instead
    of replacing the input column."""

    protobuf_options: Optional[ProtobufTransformerOptions] = None

    def as_dict(self) -> dict:
        """Serializes the Transformer into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.avro_options:
            body["avro_options"] = self.avro_options.as_dict()
        if self.format is not None:
            body["format"] = self.format.value
        if self.input_column is not None:
            body["input_column"] = self.input_column
        if self.json_options:
            body["json_options"] = self.json_options.as_dict()
        if self.output_column is not None:
            body["output_column"] = self.output_column
        if self.protobuf_options:
            body["protobuf_options"] = self.protobuf_options.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Transformer into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.avro_options:
            body["avro_options"] = self.avro_options
        if self.format is not None:
            body["format"] = self.format
        if self.input_column is not None:
            body["input_column"] = self.input_column
        if self.json_options:
            body["json_options"] = self.json_options
        if self.output_column is not None:
            body["output_column"] = self.output_column
        if self.protobuf_options:
            body["protobuf_options"] = self.protobuf_options
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Transformer:
        """Deserializes the Transformer from a dictionary."""
        return cls(
            avro_options=_from_dict(d, "avro_options", AvroTransformerOptions),
            format=_enum(d, "format", TransformerFormat),
            input_column=d.get("input_column", None),
            json_options=_from_dict(d, "json_options", JsonTransformerOptions),
            output_column=d.get("output_column", None),
            protobuf_options=_from_dict(d, "protobuf_options", ProtobufTransformerOptions),
        )


class TransformerFormat(Enum):
    AVRO = "AVRO"
    JSON = "JSON"
    PROTOBUF = "PROTOBUF"
    STRING = "STRING"


@dataclass
class Truncation:
    """Information about truncations applied to this event."""

    truncated_fields: Optional[List[TruncationTruncationDetail]] = None
    """List of fields that were truncated from this event. If empty or absent, no truncation occurred."""

    def as_dict(self) -> dict:
        """Serializes the Truncation into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.truncated_fields:
            body["truncated_fields"] = [v.as_dict() for v in self.truncated_fields]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Truncation into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.truncated_fields:
            body["truncated_fields"] = self.truncated_fields
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Truncation:
        """Deserializes the Truncation from a dictionary."""
        return cls(truncated_fields=_repeated_dict(d, "truncated_fields", TruncationTruncationDetail))


@dataclass
class TruncationTruncationDetail:
    """Details about a specific field that was truncated."""

    field_name: Optional[str] = None
    """The name of the truncated field (e.g., "error"). Corresponds to field names in PipelineEvent."""

    def as_dict(self) -> dict:
        """Serializes the TruncationTruncationDetail into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.field_name is not None:
            body["field_name"] = self.field_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TruncationTruncationDetail into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.field_name is not None:
            body["field_name"] = self.field_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TruncationTruncationDetail:
        """Deserializes the TruncationTruncationDetail from a dictionary."""
        return cls(field_name=d.get("field_name", None))


@dataclass
class UpdateInfo:
    cause: Optional[UpdateInfoCause] = None
    """What triggered this update."""

    cluster_id: Optional[str] = None
    """The ID of the cluster that the update is running on."""

    config: Optional[PipelineSpec] = None
    """The pipeline configuration with system defaults applied where unspecified by the user. Not
    returned by ListUpdates."""

    creation_time: Optional[int] = None
    """The time when this update was created."""

    full_refresh: Optional[bool] = None
    """If true, this update will reset all tables before running."""

    full_refresh_selection: Optional[List[str]] = None
    """A list of tables to update with fullRefresh. If both refresh_selection and
    full_refresh_selection are empty, this is a full graph update. Full Refresh on a table means
    that the states of the table will be reset before the refresh."""

    full_refresh_selection_by_path: Optional[List[str]] = None
    """A list of file paths that identify the tables to update with a full refresh."""

    mode: Optional[UpdateMode] = None
    """Indicates whether the update is either part of a continuous job run, or running in legacy
    continuous pipeline mode. Returned only for GetUpdate; not populated in ListUpdates responses."""

    parameters: Optional[Dict[str, str]] = None
    """Key/value map of parameters used to initiate the update"""

    pipeline_id: Optional[str] = None
    """The ID of the pipeline."""

    refresh_selection: Optional[List[str]] = None
    """A list of tables to update without fullRefresh. If both refresh_selection and
    full_refresh_selection are empty, this is a full graph update. Full Refresh on a table means
    that the states of the table will be reset before the refresh."""

    refresh_selection_by_path: Optional[List[str]] = None
    """A list of file paths that identify the tables to update."""

    state: Optional[UpdateInfoState] = None
    """The update state."""

    test_only: Optional[bool] = None
    """If true, this update is a test-only update. False or absent for other updates."""

    update_id: Optional[str] = None
    """The ID of this update."""

    validate_only: Optional[bool] = None
    """If true, this update only validates the correctness of pipeline source code but does not
    materialize or publish any datasets."""

    def as_dict(self) -> dict:
        """Serializes the UpdateInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.cause is not None:
            body["cause"] = self.cause.value
        if self.cluster_id is not None:
            body["cluster_id"] = self.cluster_id
        if self.config:
            body["config"] = self.config.as_dict()
        if self.creation_time is not None:
            body["creation_time"] = self.creation_time
        if self.full_refresh is not None:
            body["full_refresh"] = self.full_refresh
        if self.full_refresh_selection:
            body["full_refresh_selection"] = [v for v in self.full_refresh_selection]
        if self.full_refresh_selection_by_path:
            body["full_refresh_selection_by_path"] = [v for v in self.full_refresh_selection_by_path]
        if self.mode is not None:
            body["mode"] = self.mode.value
        if self.parameters:
            body["parameters"] = self.parameters
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.refresh_selection:
            body["refresh_selection"] = [v for v in self.refresh_selection]
        if self.refresh_selection_by_path:
            body["refresh_selection_by_path"] = [v for v in self.refresh_selection_by_path]
        if self.state is not None:
            body["state"] = self.state.value
        if self.test_only is not None:
            body["test_only"] = self.test_only
        if self.update_id is not None:
            body["update_id"] = self.update_id
        if self.validate_only is not None:
            body["validate_only"] = self.validate_only
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.cause is not None:
            body["cause"] = self.cause
        if self.cluster_id is not None:
            body["cluster_id"] = self.cluster_id
        if self.config:
            body["config"] = self.config
        if self.creation_time is not None:
            body["creation_time"] = self.creation_time
        if self.full_refresh is not None:
            body["full_refresh"] = self.full_refresh
        if self.full_refresh_selection:
            body["full_refresh_selection"] = self.full_refresh_selection
        if self.full_refresh_selection_by_path:
            body["full_refresh_selection_by_path"] = self.full_refresh_selection_by_path
        if self.mode is not None:
            body["mode"] = self.mode
        if self.parameters:
            body["parameters"] = self.parameters
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.refresh_selection:
            body["refresh_selection"] = self.refresh_selection
        if self.refresh_selection_by_path:
            body["refresh_selection_by_path"] = self.refresh_selection_by_path
        if self.state is not None:
            body["state"] = self.state
        if self.test_only is not None:
            body["test_only"] = self.test_only
        if self.update_id is not None:
            body["update_id"] = self.update_id
        if self.validate_only is not None:
            body["validate_only"] = self.validate_only
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateInfo:
        """Deserializes the UpdateInfo from a dictionary."""
        return cls(
            cause=_enum(d, "cause", UpdateInfoCause),
            cluster_id=d.get("cluster_id", None),
            config=_from_dict(d, "config", PipelineSpec),
            creation_time=_int64(d, "creation_time"),
            full_refresh=d.get("full_refresh", None),
            full_refresh_selection=d.get("full_refresh_selection", None),
            full_refresh_selection_by_path=d.get("full_refresh_selection_by_path", None),
            mode=_enum(d, "mode", UpdateMode),
            parameters=d.get("parameters", None),
            pipeline_id=d.get("pipeline_id", None),
            refresh_selection=d.get("refresh_selection", None),
            refresh_selection_by_path=d.get("refresh_selection_by_path", None),
            state=_enum(d, "state", UpdateInfoState),
            test_only=d.get("test_only", None),
            update_id=d.get("update_id", None),
            validate_only=d.get("validate_only", None),
        )


class UpdateInfoCause(Enum):
    """What triggered this update."""

    API_CALL = "API_CALL"
    INFRASTRUCTURE_MAINTENANCE = "INFRASTRUCTURE_MAINTENANCE"
    JOB_TASK = "JOB_TASK"
    RETRY_ON_FAILURE = "RETRY_ON_FAILURE"
    SCHEMA_CHANGE = "SCHEMA_CHANGE"
    SERVICE_UPGRADE = "SERVICE_UPGRADE"
    USER_ACTION = "USER_ACTION"


class UpdateInfoState(Enum):
    """The update state."""

    CANCELED = "CANCELED"
    COMPLETED = "COMPLETED"
    CREATED = "CREATED"
    FAILED = "FAILED"
    INITIALIZING = "INITIALIZING"
    QUEUED = "QUEUED"
    RESETTING = "RESETTING"
    RUNNING = "RUNNING"
    SETTING_UP_TABLES = "SETTING_UP_TABLES"
    STOPPING = "STOPPING"
    WAITING_FOR_RESOURCES = "WAITING_FOR_RESOURCES"


class UpdateMode(Enum):
    CONTINUOUS = "CONTINUOUS"
    DEFAULT = "DEFAULT"


@dataclass
class UpdateStateInfo:
    creation_time: Optional[str] = None
    """The time when the update was created, in ISO 8601 format."""

    state: Optional[UpdateStateInfoState] = None
    """The state of the update."""

    update_id: Optional[str] = None
    """The ID of the update."""

    def as_dict(self) -> dict:
        """Serializes the UpdateStateInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.creation_time is not None:
            body["creation_time"] = self.creation_time
        if self.state is not None:
            body["state"] = self.state.value
        if self.update_id is not None:
            body["update_id"] = self.update_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateStateInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.creation_time is not None:
            body["creation_time"] = self.creation_time
        if self.state is not None:
            body["state"] = self.state
        if self.update_id is not None:
            body["update_id"] = self.update_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateStateInfo:
        """Deserializes the UpdateStateInfo from a dictionary."""
        return cls(
            creation_time=d.get("creation_time", None),
            state=_enum(d, "state", UpdateStateInfoState),
            update_id=d.get("update_id", None),
        )


class UpdateStateInfoState(Enum):
    """The update state."""

    CANCELED = "CANCELED"
    COMPLETED = "COMPLETED"
    CREATED = "CREATED"
    FAILED = "FAILED"
    INITIALIZING = "INITIALIZING"
    QUEUED = "QUEUED"
    RESETTING = "RESETTING"
    RUNNING = "RUNNING"
    SETTING_UP_TABLES = "SETTING_UP_TABLES"
    STOPPING = "STOPPING"
    WAITING_FOR_RESOURCES = "WAITING_FOR_RESOURCES"


@dataclass
class ZendeskSupportOptions:
    """Zendesk Support specific options for ingestion"""

    start_date: Optional[str] = None
    """(Optional) Start date in YYYY-MM-DD format for the initial sync. This determines the earliest
    date from which to sync historical data."""

    def as_dict(self) -> dict:
        """Serializes the ZendeskSupportOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.start_date is not None:
            body["start_date"] = self.start_date
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ZendeskSupportOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.start_date is not None:
            body["start_date"] = self.start_date
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ZendeskSupportOptions:
        """Deserializes the ZendeskSupportOptions from a dictionary."""
        return cls(start_date=d.get("start_date", None))


class PipelinesAPI:
    """The Lakeflow Spark Declarative Pipelines API allows you to create, edit, delete, start, and view details
    about pipelines.

    Spark Declarative Pipelines is a framework for building reliable, maintainable, and testable data
    processing pipelines. You define the transformations to perform on your data, and Spark Declarative
    Pipelines manages task orchestration, cluster management, monitoring, data quality, and error handling.

    Instead of defining your data pipelines using a series of separate Apache Spark tasks, Spark Declarative
    Pipelines manages how your data is transformed based on a target schema you define for each processing
    step. You can also enforce data quality with Spark Declarative Pipelines expectations. Expectations allow
    you to define expected data quality and specify how to handle records that fail those expectations."""

    def __init__(self, api_client):
        self._api = api_client

    def wait_get_pipeline_idle(
        self,
        pipeline_id: str,
        timeout=timedelta(minutes=20),
        callback: Optional[Callable[[GetPipelineResponse], None]] = None,
    ) -> GetPipelineResponse:
        deadline = time.time() + timeout.total_seconds()
        target_states = (PipelineState.IDLE,)
        failure_states = (PipelineState.FAILED,)
        status_message = "polling..."
        attempt = 1
        while time.time() < deadline:
            poll = self.get(pipeline_id=pipeline_id)
            status = poll.state
            status_message = poll.cause
            if status in target_states:
                return poll
            if callback:
                callback(poll)
            if status in failure_states:
                msg = f"failed to reach IDLE, got {status}: {status_message}"
                raise OperationFailed(msg)
            prefix = f"pipeline_id={pipeline_id}"
            sleep = attempt
            if sleep > 10:
                # sleep 10s max per attempt
                sleep = 10
            _LOG.debug(f"{prefix}: ({status}) {status_message} (sleeping ~{sleep}s)")
            time.sleep(sleep + random.random())
            attempt += 1
        raise TimeoutError(f"timed out after {timeout}: {status_message}")

    def apply_environment(self, pipeline_id: str) -> ApplyEnvironmentRequestResponse:
        """Applies the current pipeline environment onto the pipeline compute. The environment applied can be
        used by subsequent dev-mode updates.

        :param pipeline_id: str
          The ID of the pipeline to apply the environment to.

        :returns: :class:`ApplyEnvironmentRequestResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/pipelines/{pipeline_id}/environment/apply", headers=headers)
        return ApplyEnvironmentRequestResponse.from_dict(res)

    def clone(
        self,
        pipeline_id: str,
        *,
        allow_duplicate_names: Optional[bool] = None,
        budget_policy_id: Optional[str] = None,
        catalog: Optional[str] = None,
        channel: Optional[str] = None,
        clone_mode: Optional[CloneMode] = None,
        clusters: Optional[List[PipelineCluster]] = None,
        configuration: Optional[Dict[str, str]] = None,
        continuous: Optional[bool] = None,
        deployment: Optional[PipelineDeployment] = None,
        development: Optional[bool] = None,
        edition: Optional[str] = None,
        environment: Optional[PipelinesEnvironment] = None,
        event_log: Optional[EventLogSpec] = None,
        expected_last_modified: Optional[int] = None,
        filters: Optional[Filters] = None,
        gateway_definition: Optional[IngestionGatewayPipelineDefinition] = None,
        id: Optional[str] = None,
        ingestion_definition: Optional[IngestionPipelineDefinition] = None,
        libraries: Optional[List[PipelineLibrary]] = None,
        name: Optional[str] = None,
        notifications: Optional[List[Notifications]] = None,
        parent_path: Optional[str] = None,
        photon: Optional[bool] = None,
        restart_window: Optional[RestartWindow] = None,
        root_path: Optional[str] = None,
        schema: Optional[str] = None,
        serverless: Optional[bool] = None,
        serverless_compute_id: Optional[str] = None,
        storage: Optional[str] = None,
        tags: Optional[Dict[str, str]] = None,
        target: Optional[str] = None,
        testing: Optional[PipelineTesting] = None,
        trigger: Optional[PipelineTrigger] = None,
        usage_policy_id: Optional[str] = None,
    ) -> ClonePipelineResponse:
        """Creates a new pipeline using Unity Catalog from a pipeline using Hive Metastore. This method returns
        the ID of the newly created clone. Additionally, this method starts an update for the newly created
        pipeline.

        :param pipeline_id: str
          Source pipeline to clone from
        :param allow_duplicate_names: bool (optional)
          If false, deployment will fail if name conflicts with that of another pipeline.
        :param budget_policy_id: str (optional)
          ID (UUID) of the serverless budget policy applied to this pipeline. Only supported for serverless
          pipelines.
        :param catalog: str (optional)
          A catalog in Unity Catalog to publish data from this pipeline to. Tables are published to the schema
          set in ``schema`` (or the legacy ``target``) inside this catalog, for example
          ``catalog``.``schema``.``table``; source code can also use fully qualified names to write to other
          schemas and catalogs. If ``catalog`` is not specified, the pipeline uses the legacy Hive metastore.
        :param channel: str (optional)
          Release channel that selects the pipeline runtime version: ``CURRENT`` (the default) or ``PREVIEW``,
          which runs on the upcoming runtime release.
        :param clone_mode: :class:`CloneMode` (optional)
          The type of clone to perform. Currently, only deep copies are supported
        :param clusters: List[:class:`PipelineCluster`] (optional)
          Cluster settings for this pipeline deployment. Applies to classic (non-serverless) pipelines. Omit
          this field when ``serverless`` is ``true``.
        :param configuration: Dict[str,str] (optional)
          String-String configuration for this pipeline execution.
        :param continuous: bool (optional)
          Whether the pipeline is continuous or triggered. This replaces ``trigger``.

          Deprecated: wrap the pipeline in a continuous job instead, which also lets you take advantage of
          job-level settings such as performance mode. When the pipeline is started by a continuous job, the
          job's setting takes precedence and this field is ignored.
        :param deployment: :class:`PipelineDeployment` (optional)
          Deployment type of this pipeline.
        :param development: bool (optional)
          Whether the pipeline is in Development mode. Defaults to false.

          Deprecated: set development mode for each update instead.
        :param edition: str (optional)
          Pipeline product edition: ``CORE``, ``PRO``, or ``ADVANCED``. Serverless pipelines require
          ``ADVANCED``.
        :param environment: :class:`PipelinesEnvironment` (optional)
          Environment specification for this pipeline used to install dependencies.
        :param event_log: :class:`EventLogSpec` (optional)
          Event log configuration for this pipeline
        :param expected_last_modified: int (optional)
          If present, the last-modified time of the pipeline settings before the clone. If the settings were
          modified after that time, then the request will fail with a conflict.
        :param filters: :class:`Filters` (optional)
          Filters on which Pipeline packages to include in the deployed graph.
        :param gateway_definition: :class:`IngestionGatewayPipelineDefinition` (optional)
          The definition of a gateway pipeline to support change data capture.
        :param id: str (optional)
          Unique identifier for this pipeline.
        :param ingestion_definition: :class:`IngestionPipelineDefinition` (optional)
          The configuration for a managed ingestion pipeline. These settings cannot be used with the
          'libraries', 'schema', 'target', or 'catalog' settings.
        :param libraries: List[:class:`PipelineLibrary`] (optional)
          Libraries or code needed by this deployment.
        :param name: str (optional)
          Friendly identifier for this pipeline.
        :param notifications: List[:class:`Notifications`] (optional)
          List of notification settings for this pipeline.
        :param parent_path: str (optional)
          Path of the pipeline parent folder in workspace file tree.

          If absent, the pipeline doesn't have a parent folder.

          Example: /Workspace/Projects/my_project
        :param photon: bool (optional)
          Whether Photon is enabled for this pipeline.
        :param restart_window: :class:`RestartWindow` (optional)
          Restart window of this pipeline.
        :param root_path: str (optional)
          Root path for this pipeline. This is used as the root directory when editing the pipeline in the
          Databricks user interface and it is added to sys.path when executing Python sources during pipeline
          execution.
        :param schema: str (optional)
          The default schema (database) where tables are read from or published to.
        :param serverless: bool (optional)
          Whether serverless compute is enabled for this pipeline. Serverless is the recommended compute for
          new pipelines; set this to ``true`` to run the pipeline on serverless. For notebook/file pipelines,
          omitting this field uses classic compute configured through the ``clusters`` field. When ``true``,
          omit ``clusters``; Photon is always enabled.
        :param serverless_compute_id: str (optional)
          Serverless compute ID specified by the user for serverless pipelines. Use compute_policy_id instead.
          Only one of these fields may be set.
        :param storage: str (optional)
          DBFS root directory for storing checkpoints and tables.
        :param tags: Dict[str,str] (optional)
          A map of tags associated with the pipeline. These are forwarded to the cluster as cluster tags, and
          are therefore subject to the same limitations. A maximum of 25 tags can be added to the pipeline.
        :param target: str (optional)
          Target schema (database) to add tables in this pipeline to. Exactly one of ``schema`` or ``target``
          must be specified. To publish to Unity Catalog, also specify ``catalog``. This legacy field is
          deprecated for pipeline creation in favor of the ``schema`` field.
        :param testing: :class:`PipelineTesting` (optional)
          Test configuration for this pipeline. Used only by test-only updates.
        :param trigger: :class:`PipelineTrigger` (optional)
          Which pipeline trigger to use. Deprecated: Use ``continuous`` instead.
        :param usage_policy_id: str (optional)
          Usage policy of this pipeline.

        :returns: :class:`ClonePipelineResponse`
        """

        body = {}
        if allow_duplicate_names is not None:
            body["allow_duplicate_names"] = allow_duplicate_names
        if budget_policy_id is not None:
            body["budget_policy_id"] = budget_policy_id
        if catalog is not None:
            body["catalog"] = catalog
        if channel is not None:
            body["channel"] = channel
        if clone_mode is not None:
            body["clone_mode"] = clone_mode.value
        if clusters is not None:
            body["clusters"] = [v.as_dict() for v in clusters]
        if configuration is not None:
            body["configuration"] = configuration
        if continuous is not None:
            body["continuous"] = continuous
        if deployment is not None:
            body["deployment"] = deployment.as_dict()
        if development is not None:
            body["development"] = development
        if edition is not None:
            body["edition"] = edition
        if environment is not None:
            body["environment"] = environment.as_dict()
        if event_log is not None:
            body["event_log"] = event_log.as_dict()
        if expected_last_modified is not None:
            body["expected_last_modified"] = expected_last_modified
        if filters is not None:
            body["filters"] = filters.as_dict()
        if gateway_definition is not None:
            body["gateway_definition"] = gateway_definition.as_dict()
        if id is not None:
            body["id"] = id
        if ingestion_definition is not None:
            body["ingestion_definition"] = ingestion_definition.as_dict()
        if libraries is not None:
            body["libraries"] = [v.as_dict() for v in libraries]
        if name is not None:
            body["name"] = name
        if notifications is not None:
            body["notifications"] = [v.as_dict() for v in notifications]
        if parent_path is not None:
            body["parent_path"] = parent_path
        if photon is not None:
            body["photon"] = photon
        if restart_window is not None:
            body["restart_window"] = restart_window.as_dict()
        if root_path is not None:
            body["root_path"] = root_path
        if schema is not None:
            body["schema"] = schema
        if serverless is not None:
            body["serverless"] = serverless
        if serverless_compute_id is not None:
            body["serverless_compute_id"] = serverless_compute_id
        if storage is not None:
            body["storage"] = storage
        if tags is not None:
            body["tags"] = tags
        if target is not None:
            body["target"] = target
        if testing is not None:
            body["testing"] = testing.as_dict()
        if trigger is not None:
            body["trigger"] = trigger.as_dict()
        if usage_policy_id is not None:
            body["usage_policy_id"] = usage_policy_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/pipelines/{pipeline_id}/clone", body=body, headers=headers)
        return ClonePipelineResponse.from_dict(res)

    def create(
        self,
        *,
        allow_duplicate_names: Optional[bool] = None,
        budget_policy_id: Optional[str] = None,
        catalog: Optional[str] = None,
        channel: Optional[str] = None,
        clusters: Optional[List[PipelineCluster]] = None,
        configuration: Optional[Dict[str, str]] = None,
        continuous: Optional[bool] = None,
        deployment: Optional[PipelineDeployment] = None,
        development: Optional[bool] = None,
        dry_run: Optional[bool] = None,
        edition: Optional[str] = None,
        environment: Optional[PipelinesEnvironment] = None,
        event_log: Optional[EventLogSpec] = None,
        filters: Optional[Filters] = None,
        gateway_definition: Optional[IngestionGatewayPipelineDefinition] = None,
        id: Optional[str] = None,
        ingestion_definition: Optional[IngestionPipelineDefinition] = None,
        libraries: Optional[List[PipelineLibrary]] = None,
        name: Optional[str] = None,
        notifications: Optional[List[Notifications]] = None,
        parameters: Optional[Dict[str, str]] = None,
        parent_path: Optional[str] = None,
        photon: Optional[bool] = None,
        restart_window: Optional[RestartWindow] = None,
        root_path: Optional[str] = None,
        run_as: Optional[RunAs] = None,
        schema: Optional[str] = None,
        serverless: Optional[bool] = None,
        serverless_compute_id: Optional[str] = None,
        storage: Optional[str] = None,
        tags: Optional[Dict[str, str]] = None,
        target: Optional[str] = None,
        testing: Optional[PipelineTesting] = None,
        trigger: Optional[PipelineTrigger] = None,
        usage_policy_id: Optional[str] = None,
    ) -> CreatePipelineResponse:
        """Creates a new data processing pipeline based on the requested configuration. If successful, this
        method returns the ID of the new pipeline.

        :param allow_duplicate_names: bool (optional)
          If false, deployment will fail if name conflicts with that of another pipeline.

          Ignored when ``parent_path`` is set. A pipeline in a workspace folder must have a name that is
          unique within that folder, and creation fails if the folder already contains an object with the same
          name.
        :param budget_policy_id: str (optional)
          ID (UUID) of the serverless budget policy applied to this pipeline. Only supported for serverless
          pipelines.
        :param catalog: str (optional)
          A catalog in Unity Catalog to publish data from this pipeline to. Tables are published to the schema
          set in ``schema`` (or the legacy ``target``) inside this catalog, for example
          ``catalog``.``schema``.``table``; source code can also use fully qualified names to write to other
          schemas and catalogs. If ``catalog`` is not specified, the pipeline uses the legacy Hive metastore.
        :param channel: str (optional)
          Release channel that selects the pipeline runtime version: ``CURRENT`` (the default) or ``PREVIEW``,
          which runs on the upcoming runtime release.
        :param clusters: List[:class:`PipelineCluster`] (optional)
          Cluster settings for this pipeline deployment. Applies to classic (non-serverless) pipelines. Omit
          this field when ``serverless`` is ``true``.
        :param configuration: Dict[str,str] (optional)
          String-String configuration for this pipeline execution.
        :param continuous: bool (optional)
          Whether the pipeline is continuous or triggered. This replaces ``trigger``.

          Deprecated: wrap the pipeline in a continuous job instead, which also lets you take advantage of
          job-level settings such as performance mode. When the pipeline is started by a continuous job, the
          job's setting takes precedence and this field is ignored.
        :param deployment: :class:`PipelineDeployment` (optional)
          Deployment type of this pipeline.
        :param development: bool (optional)
          Whether the pipeline is in Development mode. Defaults to false.

          Deprecated: set development mode for each update instead.
        :param dry_run: bool (optional)
          If true, no pipeline is created. The response contains the settings that would be applied, with
          server defaults filled in, instead of a pipeline ID.
        :param edition: str (optional)
          Pipeline product edition: ``CORE``, ``PRO``, or ``ADVANCED``. Serverless pipelines require
          ``ADVANCED``.
        :param environment: :class:`PipelinesEnvironment` (optional)
          Environment specification for this pipeline used to install dependencies.
        :param event_log: :class:`EventLogSpec` (optional)
          Event log configuration for this pipeline
        :param filters: :class:`Filters` (optional)
          Filters on which Pipeline packages to include in the deployed graph.
        :param gateway_definition: :class:`IngestionGatewayPipelineDefinition` (optional)
          The definition of a gateway pipeline to support change data capture.
        :param id: str (optional)
          Unique identifier for this pipeline.
        :param ingestion_definition: :class:`IngestionPipelineDefinition` (optional)
          The configuration for a managed ingestion pipeline. These settings cannot be used with the
          'libraries', 'schema', 'target', or 'catalog' settings.
        :param libraries: List[:class:`PipelineLibrary`] (optional)
          Libraries or code needed by this deployment.
        :param name: str (optional)
          Friendly identifier for this pipeline.
        :param notifications: List[:class:`Notifications`] (optional)
          List of notification settings for this pipeline.
        :param parameters: Dict[str,str] (optional)
          Key/value map of default parameters to use for pipeline execution. Maximum total size: 10k
          characters (JSON format)
        :param parent_path: str (optional)
          Path of the pipeline parent folder in workspace file tree.

          If absent, the pipeline doesn't have a parent folder.

          Example: /Workspace/Projects/my_project
        :param photon: bool (optional)
          Whether Photon is enabled for this pipeline.
        :param restart_window: :class:`RestartWindow` (optional)
          Restart window of this pipeline.
        :param root_path: str (optional)
          Root path for this pipeline. This is used as the root directory when editing the pipeline in the
          Databricks user interface and it is added to sys.path when executing Python sources during pipeline
          execution.
        :param run_as: :class:`RunAs` (optional)
          The user or service principal that the pipeline runs as. If not specified, the pipeline runs as the
          user who created the pipeline.
        :param schema: str (optional)
          The default schema (database) where tables are read from or published to.
        :param serverless: bool (optional)
          Whether serverless compute is enabled for this pipeline. Serverless is the recommended compute for
          new pipelines; set this to ``true`` to run the pipeline on serverless. For notebook/file pipelines,
          omitting this field uses classic compute configured through the ``clusters`` field. When ``true``,
          omit ``clusters``; Photon is always enabled.
        :param serverless_compute_id: str (optional)
          Serverless compute ID specified by the user for serverless pipelines. Use compute_policy_id instead.
          Only one of these fields may be set.
        :param storage: str (optional)
          DBFS root directory for storing checkpoints and tables.
        :param tags: Dict[str,str] (optional)
          A map of tags associated with the pipeline. These are forwarded to the cluster as cluster tags, and
          are therefore subject to the same limitations. A maximum of 25 tags can be added to the pipeline.
        :param target: str (optional)
          Target schema (database) to add tables in this pipeline to. Exactly one of ``schema`` or ``target``
          must be specified. To publish to Unity Catalog, also specify ``catalog``. This legacy field is
          deprecated for pipeline creation in favor of the ``schema`` field.
        :param testing: :class:`PipelineTesting` (optional)
          Test configuration for this pipeline. Used only by test-only updates.
        :param trigger: :class:`PipelineTrigger` (optional)
          Which pipeline trigger to use. Deprecated: Use ``continuous`` instead.
        :param usage_policy_id: str (optional)
          Usage policy of this pipeline.

        :returns: :class:`CreatePipelineResponse`
        """

        body = {}
        if allow_duplicate_names is not None:
            body["allow_duplicate_names"] = allow_duplicate_names
        if budget_policy_id is not None:
            body["budget_policy_id"] = budget_policy_id
        if catalog is not None:
            body["catalog"] = catalog
        if channel is not None:
            body["channel"] = channel
        if clusters is not None:
            body["clusters"] = [v.as_dict() for v in clusters]
        if configuration is not None:
            body["configuration"] = configuration
        if continuous is not None:
            body["continuous"] = continuous
        if deployment is not None:
            body["deployment"] = deployment.as_dict()
        if development is not None:
            body["development"] = development
        if dry_run is not None:
            body["dry_run"] = dry_run
        if edition is not None:
            body["edition"] = edition
        if environment is not None:
            body["environment"] = environment.as_dict()
        if event_log is not None:
            body["event_log"] = event_log.as_dict()
        if filters is not None:
            body["filters"] = filters.as_dict()
        if gateway_definition is not None:
            body["gateway_definition"] = gateway_definition.as_dict()
        if id is not None:
            body["id"] = id
        if ingestion_definition is not None:
            body["ingestion_definition"] = ingestion_definition.as_dict()
        if libraries is not None:
            body["libraries"] = [v.as_dict() for v in libraries]
        if name is not None:
            body["name"] = name
        if notifications is not None:
            body["notifications"] = [v.as_dict() for v in notifications]
        if parameters is not None:
            body["parameters"] = parameters
        if parent_path is not None:
            body["parent_path"] = parent_path
        if photon is not None:
            body["photon"] = photon
        if restart_window is not None:
            body["restart_window"] = restart_window.as_dict()
        if root_path is not None:
            body["root_path"] = root_path
        if run_as is not None:
            body["run_as"] = run_as.as_dict()
        if schema is not None:
            body["schema"] = schema
        if serverless is not None:
            body["serverless"] = serverless
        if serverless_compute_id is not None:
            body["serverless_compute_id"] = serverless_compute_id
        if storage is not None:
            body["storage"] = storage
        if tags is not None:
            body["tags"] = tags
        if target is not None:
            body["target"] = target
        if testing is not None:
            body["testing"] = testing.as_dict()
        if trigger is not None:
            body["trigger"] = trigger.as_dict()
        if usage_policy_id is not None:
            body["usage_policy_id"] = usage_policy_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/pipelines", body=body, headers=headers)
        return CreatePipelineResponse.from_dict(res)

    def delete(self, pipeline_id: str, *, cascade: Optional[bool] = None, force: Optional[bool] = None):
        """Deletes a pipeline. If the pipeline publishes to Unity Catalog, pipeline deletion will cascade to all
        pipeline tables. Please reach out to Databricks support for assistance to undo this action.

        :param pipeline_id: str
          The ID of the pipeline to delete.
        :param cascade: bool (optional)
          If false, pipeline deletion will not cascade to its datasets (MVs, STs, Views). By default, this
          parameter will be true and all tables will be deleted with the pipeline.
        :param force: bool (optional)
          If true, deletion will proceed even if resource cleanup fails. By default, deletion will fail if
          resources cleanup is required but fails.


        """

        query = {}
        if cascade is not None:
            query["cascade"] = cascade
        if force is not None:
            query["force"] = force
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/pipelines/{pipeline_id}", query=query, headers=headers)

    def get(self, pipeline_id: str) -> GetPipelineResponse:
        """Returns the details of a pipeline, including its settings, current state, and the status of its most
        recent updates.

        :param pipeline_id: str
          The ID of the pipeline.

        :returns: :class:`GetPipelineResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/pipelines/{pipeline_id}", headers=headers)
        return GetPipelineResponse.from_dict(res)

    def get_permission_levels(self, pipeline_id: str) -> GetPipelinePermissionLevelsResponse:
        """Gets the permission levels that a user can have on an object.

        :param pipeline_id: str
          The pipeline for which to get or manage permissions.

        :returns: :class:`GetPipelinePermissionLevelsResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/permissions/pipelines/{pipeline_id}/permissionLevels", headers=headers)
        return GetPipelinePermissionLevelsResponse.from_dict(res)

    def get_permissions(self, pipeline_id: str) -> PipelinePermissions:
        """Gets the permissions of a pipeline. Pipelines can inherit permissions from their root object.

        :param pipeline_id: str
          The pipeline for which to get or manage permissions.

        :returns: :class:`PipelinePermissions`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/permissions/pipelines/{pipeline_id}", headers=headers)
        return PipelinePermissions.from_dict(res)

    def get_update(self, pipeline_id: str, update_id: str) -> GetUpdateResponse:
        """Gets an update from an active pipeline.

        :param pipeline_id: str
          The ID of the pipeline.
        :param update_id: str
          The ID of the update.

        :returns: :class:`GetUpdateResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/pipelines/{pipeline_id}/updates/{update_id}", headers=headers)
        return GetUpdateResponse.from_dict(res)

    def list_graph_elements(
        self, pipeline_id: str, update_id: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[GraphElement]:
        """Lists the elements of a completed pipeline update's graph (datasets, sinks and flows) with the data
        dependencies between them.

        Error messages for these cases start with a stable reason token:

        - GRAPH_NOT_READY (NOT_FOUND): the update has not finished or its graph is still being written. Retry
          later.
        - NO_GRAPH (NOT_FOUND): the update finished without recording a graph. Retrying does not help.
          REQUEST_LIMIT_EXCEEDED means the caller exceeded its rate limit.

        :param pipeline_id: str
          ID of the pipeline.
        :param update_id: str
          ID of the pipeline update. The update must have completed.
        :param page_size: int (optional)
          Maximum number of elements to return in one page. The server picks a default when unset and caps
          larger values.
        :param page_token: str (optional)
          Page token from a previous response's next_page_token. pipeline_id and update_id must match the
          request that returned the token.

        :returns: Iterator over :class:`GraphElement`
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
                f"/api/2.0/pipelines/{pipeline_id}/updates/{update_id}/graph/elements",
                query=query,
                headers=headers,
            )
            if "graph_elements" in json:
                for v in json["graph_elements"]:
                    yield GraphElement.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_pipeline_events(
        self,
        pipeline_id: str,
        *,
        filter: Optional[str] = None,
        max_results: Optional[int] = None,
        order_by: Optional[List[str]] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[PipelineEvent]:
        """Retrieves events for a pipeline.

        :param pipeline_id: str
          The pipeline to return events for.
        :param filter: str (optional)
          Criteria to select a subset of results, expressed using a SQL-like syntax. The supported filters
          are:

          1. level='INFO' (or WARN or ERROR)
          2. level in ('INFO', 'WARN')
          3. id='[event-id]'
          4. timestamp > 'TIMESTAMP' (or >=,<,<=,=)

          Composite expressions are supported, for example: level in ('ERROR', 'WARN') AND timestamp>
          '2021-07-22T06:37:33.083Z'
        :param max_results: int (optional)
          Max number of entries to return in a single page. The system may return fewer than max_results
          events in a response, even if there are more events available.
        :param order_by: List[str] (optional)
          A string indicating a sort order by timestamp for the results, for example, ["timestamp asc"]. The
          sort order can be ascending or descending. By default, events are returned in descending order by
          timestamp.
        :param page_token: str (optional)
          Page token returned by previous call. This field is mutually exclusive with all fields in this
          request except max_results. An error is returned if any fields other than max_results are set when
          this field is set.

        :returns: Iterator over :class:`PipelineEvent`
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
            json = self._api.do("GET", f"/api/2.0/pipelines/{pipeline_id}/events", query=query, headers=headers)
            if "events" in json:
                for v in json["events"]:
                    yield PipelineEvent.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_pipelines(
        self,
        *,
        filter: Optional[str] = None,
        max_results: Optional[int] = None,
        order_by: Optional[List[str]] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[PipelineStateInfo]:
        """Lists pipelines defined in the Spark Declarative Pipelines system.

        :param filter: str (optional)
          Select a subset of results based on the specified criteria. The supported filters are:

          - ``notebook='<path>'`` to select pipelines that reference the provided notebook path.
          - ``name LIKE '[pattern]'`` to select pipelines with a name that matches pattern. Wildcards are
            supported, for example: ``name LIKE '%shopping%'``

          Composite filters are not supported. This field is optional.
        :param max_results: int (optional)
          The maximum number of entries to return in a single page. The system may return fewer than
          max_results pipelines in a response, even if there are more pipelines available. This field is
          optional. The default value is 25. The maximum value is 100. An error is returned if the value of
          max_results is greater than 100.
        :param order_by: List[str] (optional)
          A list of strings specifying the order of results. The supported order_by field is id. The default
          is id asc. This field is optional.
        :param page_token: str (optional)
          Page token returned by previous call

        :returns: Iterator over :class:`PipelineStateInfo`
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
            json = self._api.do("GET", "/api/2.0/pipelines", query=query, headers=headers)
            if "statuses" in json:
                for v in json["statuses"]:
                    yield PipelineStateInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_updates(
        self,
        pipeline_id: str,
        *,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
        until_update_id: Optional[str] = None,
    ) -> ListUpdatesResponse:
        """List updates for an active pipeline.

        :param pipeline_id: str
          The pipeline to return updates for.
        :param max_results: int (optional)
          Max number of entries to return in a single page.
        :param page_token: str (optional)
          Page token returned by previous call
        :param until_update_id: str (optional)
          If present, returns updates until and including this update_id.

        :returns: :class:`ListUpdatesResponse`
        """

        query = {}
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        if until_update_id is not None:
            query["until_update_id"] = until_update_id
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/pipelines/{pipeline_id}/updates", query=query, headers=headers)
        return ListUpdatesResponse.from_dict(res)

    def set_permissions(
        self, pipeline_id: str, *, access_control_list: Optional[List[PipelineAccessControlRequest]] = None
    ) -> PipelinePermissions:
        """Sets permissions on an object, replacing existing permissions if they exist. Deletes all direct
        permissions if none are specified. Objects can inherit permissions from their root object.

        :param pipeline_id: str
          The pipeline for which to get or manage permissions.
        :param access_control_list: List[:class:`PipelineAccessControlRequest`] (optional)

        :returns: :class:`PipelinePermissions`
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

        res = self._api.do("PUT", f"/api/2.0/permissions/pipelines/{pipeline_id}", body=body, headers=headers)
        return PipelinePermissions.from_dict(res)

    def start_update(
        self,
        pipeline_id: str,
        *,
        cause: Optional[StartUpdateCause] = None,
        development: Optional[bool] = None,
        full_refresh: Optional[bool] = None,
        full_refresh_selection: Optional[List[str]] = None,
        full_refresh_selection_by_path: Optional[List[str]] = None,
        parameters: Optional[Dict[str, str]] = None,
        refresh_selection: Optional[List[str]] = None,
        refresh_selection_by_path: Optional[List[str]] = None,
        repair_requests: Optional[List[RepairRequest]] = None,
        replace_where_overrides: Optional[List[ReplaceWhereOverride]] = None,
        reset_checkpoint_selection: Optional[List[str]] = None,
        rewind_spec: Optional[RewindSpec] = None,
        test_only: Optional[bool] = None,
        test_options: Optional[PipelineTestOptions] = None,
        validate_only: Optional[bool] = None,
    ) -> StartUpdateResponse:
        """Starts a new update for the pipeline. If there is already an active update for the pipeline, the
        request will fail and the active update will remain running.

        :param pipeline_id: str
          The ID of the pipeline to start an update for.
        :param cause: :class:`StartUpdateCause` (optional)
          What triggered this update, as recorded in the update's ``cause``. Defaults to ``API_CALL``.
        :param development: bool (optional)
          Whether the update is started in the development mode. This is recommended for interactive
          development and testing. Reuses compute for faster iteration and disables automatic retries. Not
          recommended for production.
        :param full_refresh: bool (optional)
          If true, this update will reset all tables before running.
        :param full_refresh_selection: List[str] (optional)
          A list of tables to update with fullRefresh. If both refresh_selection and full_refresh_selection
          are empty, this is a full graph update. Full Refresh on a table means that the states of the table
          will be reset before the refresh.
        :param full_refresh_selection_by_path: List[str] (optional)
          A list of file paths that identify the tables to update with a full refresh.
        :param parameters: Dict[str,str] (optional)
          Key/value map of parameters to pass to the pipeline execution
        :param refresh_selection: List[str] (optional)
          A list of tables to update without fullRefresh. If both refresh_selection and full_refresh_selection
          are empty, this is a full graph update. Full Refresh on a table means that the states of the table
          will be reset before the refresh.
        :param refresh_selection_by_path: List[str] (optional)
          A list of file paths that identify the tables to update.
        :param repair_requests: List[:class:`RepairRequest`] (optional)
          A list of repair requests to fix broken destination tables in a CDC managed ingestion pipeline. Each
          request specifies a repair action and the tables it applies to. When repair requests are specified,
          ``full_refresh`` must be false and ``full_refresh_selection`` must be empty. ``refresh_selection``
          can name tables to refresh or use ``"*"`` to refresh all tables. Other selection fields must be
          empty. A table listed in both ``refresh_selection`` and ``tables_to_repair`` receives the requested
          repair.
        :param replace_where_overrides: List[:class:`ReplaceWhereOverride`] (optional)
          A list of predicate overrides for replace_where flows in this update. Only replace_where flows may
          be specified. Flows not listed use their original predicate.
        :param reset_checkpoint_selection: List[str] (optional)
          A list of flows for which this update should reset the streaming checkpoint. This selection will not
          clear the data in the flow's target table. Flows in this list may also appear in refresh_selection
          and full_refresh_selection.
        :param rewind_spec: :class:`RewindSpec` (optional)
          The information about the requested rewind operation. If specified this is a rewind mode update.
        :param test_only: bool (optional)
          If true, this is a test-only update: it runs the pipeline's tests and does not update the pipeline's
          datasets. Requires a triggered pipeline with ``testing.sources`` declared. A failing test does not
          stop the other tests. The update is ``COMPLETED`` if at least one test is collected and no test
          fails or errors (skipped tests count as collected). Otherwise the update is ``FAILED``, including
          when no tests are collected. Cannot be combined with ``full_refresh``, ``refresh_selection``,
          ``full_refresh_selection``, ``validate_only``, or ``explore_only``. Use
          ``test_options.test_selection`` to select tests rather than pipeline tables.
        :param test_options: :class:`PipelineTestOptions` (optional)
          Options for selecting the tests that this test-only update runs. Requires ``test_only``. When
          absent, every test in the pipeline's test sources runs.
        :param validate_only: bool (optional)
          If true, this update only validates the correctness of pipeline source code but does not materialize
          or publish any datasets.

        :returns: :class:`StartUpdateResponse`
        """

        body = {}
        if cause is not None:
            body["cause"] = cause.value
        if development is not None:
            body["development"] = development
        if full_refresh is not None:
            body["full_refresh"] = full_refresh
        if full_refresh_selection is not None:
            body["full_refresh_selection"] = [v for v in full_refresh_selection]
        if full_refresh_selection_by_path is not None:
            body["full_refresh_selection_by_path"] = [v for v in full_refresh_selection_by_path]
        if parameters is not None:
            body["parameters"] = parameters
        if refresh_selection is not None:
            body["refresh_selection"] = [v for v in refresh_selection]
        if refresh_selection_by_path is not None:
            body["refresh_selection_by_path"] = [v for v in refresh_selection_by_path]
        if repair_requests is not None:
            body["repair_requests"] = [v.as_dict() for v in repair_requests]
        if replace_where_overrides is not None:
            body["replace_where_overrides"] = [v.as_dict() for v in replace_where_overrides]
        if reset_checkpoint_selection is not None:
            body["reset_checkpoint_selection"] = [v for v in reset_checkpoint_selection]
        if rewind_spec is not None:
            body["rewind_spec"] = rewind_spec.as_dict()
        if test_only is not None:
            body["test_only"] = test_only
        if test_options is not None:
            body["test_options"] = test_options.as_dict()
        if validate_only is not None:
            body["validate_only"] = validate_only
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/pipelines/{pipeline_id}/updates", body=body, headers=headers)
        return StartUpdateResponse.from_dict(res)

    def stop(self, pipeline_id: str) -> Wait[GetPipelineResponse]:
        """Stops the pipeline by canceling the active update. If there is no active update for the pipeline, this
        request is a no-op.

        :param pipeline_id: str
          The ID of the pipeline to stop.

        :returns:
          Long-running operation waiter for :class:`GetPipelineResponse`.
          See :method:wait_get_pipeline_idle for more details.
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        op_response = self._api.do("POST", f"/api/2.0/pipelines/{pipeline_id}/stop", headers=headers)
        return Wait(self.wait_get_pipeline_idle, pipeline_id=pipeline_id)

    def stop_and_wait(self, pipeline_id: str, timeout=timedelta(minutes=20)) -> GetPipelineResponse:
        return self.stop(pipeline_id=pipeline_id).result(timeout=timeout)

    def update(
        self,
        pipeline_id: str,
        *,
        allow_duplicate_names: Optional[bool] = None,
        budget_policy_id: Optional[str] = None,
        catalog: Optional[str] = None,
        channel: Optional[str] = None,
        clusters: Optional[List[PipelineCluster]] = None,
        configuration: Optional[Dict[str, str]] = None,
        continuous: Optional[bool] = None,
        deployment: Optional[PipelineDeployment] = None,
        development: Optional[bool] = None,
        edition: Optional[str] = None,
        environment: Optional[PipelinesEnvironment] = None,
        event_log: Optional[EventLogSpec] = None,
        expected_last_modified: Optional[int] = None,
        filters: Optional[Filters] = None,
        gateway_definition: Optional[IngestionGatewayPipelineDefinition] = None,
        id: Optional[str] = None,
        ingestion_definition: Optional[IngestionPipelineDefinition] = None,
        libraries: Optional[List[PipelineLibrary]] = None,
        name: Optional[str] = None,
        notifications: Optional[List[Notifications]] = None,
        parameters: Optional[Dict[str, str]] = None,
        parent_path: Optional[str] = None,
        photon: Optional[bool] = None,
        restart_window: Optional[RestartWindow] = None,
        root_path: Optional[str] = None,
        run_as: Optional[RunAs] = None,
        schema: Optional[str] = None,
        serverless: Optional[bool] = None,
        serverless_compute_id: Optional[str] = None,
        storage: Optional[str] = None,
        tags: Optional[Dict[str, str]] = None,
        target: Optional[str] = None,
        testing: Optional[PipelineTesting] = None,
        trigger: Optional[PipelineTrigger] = None,
        usage_policy_id: Optional[str] = None,
    ):
        """Updates a pipeline with the supplied configuration.

        :param pipeline_id: str
          Unique identifier for this pipeline.
        :param allow_duplicate_names: bool (optional)
          If false, deployment will fail if name has changed and conflicts with the name of another pipeline.

          Ignored when the pipeline is in a workspace folder or the request sets ``parent_path``. Renaming or
          moving such a pipeline fails if the target folder already contains an object with the same name.
        :param budget_policy_id: str (optional)
          ID (UUID) of the serverless budget policy applied to this pipeline. Only supported for serverless
          pipelines.
        :param catalog: str (optional)
          A catalog in Unity Catalog to publish data from this pipeline to. Tables are published to the schema
          set in ``schema`` (or the legacy ``target``) inside this catalog, for example
          ``catalog``.``schema``.``table``; source code can also use fully qualified names to write to other
          schemas and catalogs. If ``catalog`` is not specified, the pipeline uses the legacy Hive metastore.
        :param channel: str (optional)
          Release channel that selects the pipeline runtime version: ``CURRENT`` (the default) or ``PREVIEW``,
          which runs on the upcoming runtime release.
        :param clusters: List[:class:`PipelineCluster`] (optional)
          Cluster settings for this pipeline deployment. Applies to classic (non-serverless) pipelines. Omit
          this field when ``serverless`` is ``true``.
        :param configuration: Dict[str,str] (optional)
          String-String configuration for this pipeline execution.
        :param continuous: bool (optional)
          Whether the pipeline is continuous or triggered. This replaces ``trigger``.

          Deprecated: wrap the pipeline in a continuous job instead, which also lets you take advantage of
          job-level settings such as performance mode. When the pipeline is started by a continuous job, the
          job's setting takes precedence and this field is ignored.
        :param deployment: :class:`PipelineDeployment` (optional)
          Deployment type of this pipeline.
        :param development: bool (optional)
          Whether the pipeline is in Development mode. Defaults to false.

          Deprecated: set development mode for each update instead.
        :param edition: str (optional)
          Pipeline product edition: ``CORE``, ``PRO``, or ``ADVANCED``. Serverless pipelines require
          ``ADVANCED``.
        :param environment: :class:`PipelinesEnvironment` (optional)
          Environment specification for this pipeline used to install dependencies.
        :param event_log: :class:`EventLogSpec` (optional)
          Event log configuration for this pipeline
        :param expected_last_modified: int (optional)
          If present, the last-modified time of the pipeline settings before the edit. If the settings were
          modified after that time, then the request will fail with a conflict.
        :param filters: :class:`Filters` (optional)
          Filters on which Pipeline packages to include in the deployed graph.
        :param gateway_definition: :class:`IngestionGatewayPipelineDefinition` (optional)
          The definition of a gateway pipeline to support change data capture.
        :param id: str (optional)
          Unique identifier for this pipeline.
        :param ingestion_definition: :class:`IngestionPipelineDefinition` (optional)
          The configuration for a managed ingestion pipeline. These settings cannot be used with the
          'libraries', 'schema', 'target', or 'catalog' settings.
        :param libraries: List[:class:`PipelineLibrary`] (optional)
          Libraries or code needed by this deployment.
        :param name: str (optional)
          Friendly identifier for this pipeline.
        :param notifications: List[:class:`Notifications`] (optional)
          List of notification settings for this pipeline.
        :param parameters: Dict[str,str] (optional)
          Key/value map of default parameters to use for pipeline execution. Maximum total size: 10k
          characters (JSON format)
        :param parent_path: str (optional)
          Path of the pipeline parent folder in workspace file tree.

          If absent, the pipeline doesn't have a parent folder.

          Example: /Workspace/Projects/my_project
        :param photon: bool (optional)
          Whether Photon is enabled for this pipeline.
        :param restart_window: :class:`RestartWindow` (optional)
          Restart window of this pipeline.
        :param root_path: str (optional)
          Root path for this pipeline. This is used as the root directory when editing the pipeline in the
          Databricks user interface and it is added to sys.path when executing Python sources during pipeline
          execution.
        :param run_as: :class:`RunAs` (optional)
          The user or service principal that the pipeline runs as.
        :param schema: str (optional)
          The default schema (database) where tables are read from or published to.
        :param serverless: bool (optional)
          Whether serverless compute is enabled for this pipeline. Serverless is the recommended compute for
          new pipelines; set this to ``true`` to run the pipeline on serverless. For notebook/file pipelines,
          omitting this field uses classic compute configured through the ``clusters`` field. When ``true``,
          omit ``clusters``; Photon is always enabled.
        :param serverless_compute_id: str (optional)
          Serverless compute ID specified by the user for serverless pipelines. Use compute_policy_id instead.
          Only one of these fields may be set.
        :param storage: str (optional)
          DBFS root directory for storing checkpoints and tables.
        :param tags: Dict[str,str] (optional)
          A map of tags associated with the pipeline. These are forwarded to the cluster as cluster tags, and
          are therefore subject to the same limitations. A maximum of 25 tags can be added to the pipeline.
        :param target: str (optional)
          Target schema (database) to add tables in this pipeline to. Exactly one of ``schema`` or ``target``
          must be specified. To publish to Unity Catalog, also specify ``catalog``. This legacy field is
          deprecated for pipeline creation in favor of the ``schema`` field.
        :param testing: :class:`PipelineTesting` (optional)
          Test configuration for this pipeline. Used only by test-only updates.
        :param trigger: :class:`PipelineTrigger` (optional)
          Which pipeline trigger to use. Deprecated: Use ``continuous`` instead.
        :param usage_policy_id: str (optional)
          Usage policy of this pipeline.


        """

        body = {}
        if allow_duplicate_names is not None:
            body["allow_duplicate_names"] = allow_duplicate_names
        if budget_policy_id is not None:
            body["budget_policy_id"] = budget_policy_id
        if catalog is not None:
            body["catalog"] = catalog
        if channel is not None:
            body["channel"] = channel
        if clusters is not None:
            body["clusters"] = [v.as_dict() for v in clusters]
        if configuration is not None:
            body["configuration"] = configuration
        if continuous is not None:
            body["continuous"] = continuous
        if deployment is not None:
            body["deployment"] = deployment.as_dict()
        if development is not None:
            body["development"] = development
        if edition is not None:
            body["edition"] = edition
        if environment is not None:
            body["environment"] = environment.as_dict()
        if event_log is not None:
            body["event_log"] = event_log.as_dict()
        if expected_last_modified is not None:
            body["expected_last_modified"] = expected_last_modified
        if filters is not None:
            body["filters"] = filters.as_dict()
        if gateway_definition is not None:
            body["gateway_definition"] = gateway_definition.as_dict()
        if id is not None:
            body["id"] = id
        if ingestion_definition is not None:
            body["ingestion_definition"] = ingestion_definition.as_dict()
        if libraries is not None:
            body["libraries"] = [v.as_dict() for v in libraries]
        if name is not None:
            body["name"] = name
        if notifications is not None:
            body["notifications"] = [v.as_dict() for v in notifications]
        if parameters is not None:
            body["parameters"] = parameters
        if parent_path is not None:
            body["parent_path"] = parent_path
        if photon is not None:
            body["photon"] = photon
        if restart_window is not None:
            body["restart_window"] = restart_window.as_dict()
        if root_path is not None:
            body["root_path"] = root_path
        if run_as is not None:
            body["run_as"] = run_as.as_dict()
        if schema is not None:
            body["schema"] = schema
        if serverless is not None:
            body["serverless"] = serverless
        if serverless_compute_id is not None:
            body["serverless_compute_id"] = serverless_compute_id
        if storage is not None:
            body["storage"] = storage
        if tags is not None:
            body["tags"] = tags
        if target is not None:
            body["target"] = target
        if testing is not None:
            body["testing"] = testing.as_dict()
        if trigger is not None:
            body["trigger"] = trigger.as_dict()
        if usage_policy_id is not None:
            body["usage_policy_id"] = usage_policy_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("PUT", f"/api/2.0/pipelines/{pipeline_id}", body=body, headers=headers)

    def update_permissions(
        self, pipeline_id: str, *, access_control_list: Optional[List[PipelineAccessControlRequest]] = None
    ) -> PipelinePermissions:
        """Updates the permissions on a pipeline. Pipelines can inherit permissions from their root object.

        :param pipeline_id: str
          The pipeline for which to get or manage permissions.
        :param access_control_list: List[:class:`PipelineAccessControlRequest`] (optional)

        :returns: :class:`PipelinePermissions`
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

        res = self._api.do("PATCH", f"/api/2.0/permissions/pipelines/{pipeline_id}", body=body, headers=headers)
        return PipelinePermissions.from_dict(res)
