Spark Declarative Pipelines
===========================

These dataclasses are used in the SDK to represent API requests and responses for services in the ``databricks.sdk.service.pipelines`` module.

.. py:currentmodule:: databricks.sdk.service.pipelines
.. autoclass:: AdobeAnalyticsOptions
   :members:
   :undoc-members:

.. py:class:: AdobeAnalyticsOptionsAdobeAnalyticsAggregationWindow

   The report's leading time dimension (aggregation grain).

   .. py:attribute:: DAY
      :value: "DAY"

   .. py:attribute:: HOUR
      :value: "HOUR"

   .. py:attribute:: MONTH
      :value: "MONTH"

   .. py:attribute:: QUARTER
      :value: "QUARTER"

   .. py:attribute:: WEEK
      :value: "WEEK"

   .. py:attribute:: YEAR
      :value: "YEAR"

.. autoclass:: AdobeAnalyticsOptionsAdobeAnalyticsCustomReportOptions
   :members:
   :undoc-members:

.. autoclass:: ApiSourceConnectorConfig
   :members:
   :undoc-members:

.. autoclass:: ApiSourceConnectorOptions
   :members:
   :undoc-members:

.. autoclass:: ApplyEnvironmentRequestResponse
   :members:
   :undoc-members:

.. autoclass:: AutoFullRefreshPolicy
   :members:
   :undoc-members:

.. autoclass:: AvroTransformerOptions
   :members:
   :undoc-members:

.. py:class:: CloneMode

   Enum to specify which mode of clone to execute

   .. py:attribute:: MIGRATE_TO_UC
      :value: "MIGRATE_TO_UC"

.. autoclass:: ClonePipelineResponse
   :members:
   :undoc-members:

.. autoclass:: ConfluenceConnectorOptions
   :members:
   :undoc-members:

.. autoclass:: ConfluentSchemaRegistryOptions
   :members:
   :undoc-members:

.. autoclass:: ConnectionParameters
   :members:
   :undoc-members:

.. autoclass:: ConnectorOptions
   :members:
   :undoc-members:

.. py:class:: ConnectorType

   For certain database sources LakeFlow Connect offers both query based and cdc ingestion, ConnectorType can bse used to convey the type of ingestion. If connection_name is provided for database sources, we default to Query Based ingestion

   .. py:attribute:: CDC
      :value: "CDC"

   .. py:attribute:: QUERY_BASED
      :value: "QUERY_BASED"

.. autoclass:: CreatePipelineResponse
   :members:
   :undoc-members:

.. autoclass:: CronTrigger
   :members:
   :undoc-members:

.. autoclass:: DataPlaneId
   :members:
   :undoc-members:

.. autoclass:: DataStagingOptions
   :members:
   :undoc-members:

.. autoclass:: Dataset
   :members:
   :undoc-members:

.. py:class:: DatasetType

   The type of a pipeline dataset.

   .. py:attribute:: DATASET_TYPE_UNKNOWN
      :value: "DATASET_TYPE_UNKNOWN"

   .. py:attribute:: MANAGED_TABLE
      :value: "MANAGED_TABLE"

   .. py:attribute:: MATERIALIZED_VIEW
      :value: "MATERIALIZED_VIEW"

   .. py:attribute:: STREAMING_TABLE
      :value: "STREAMING_TABLE"

   .. py:attribute:: TABLE
      :value: "TABLE"

   .. py:attribute:: VIEW
      :value: "VIEW"

.. py:class:: DayOfWeek

   Days of week in which the window is allowed to happen. If not specified all days of the week will be used.

   .. py:attribute:: FRIDAY
      :value: "FRIDAY"

   .. py:attribute:: MONDAY
      :value: "MONDAY"

   .. py:attribute:: SATURDAY
      :value: "SATURDAY"

   .. py:attribute:: SUNDAY
      :value: "SUNDAY"

   .. py:attribute:: THURSDAY
      :value: "THURSDAY"

   .. py:attribute:: TUESDAY
      :value: "TUESDAY"

   .. py:attribute:: WEDNESDAY
      :value: "WEDNESDAY"

.. autoclass:: DeletePipelineResponse
   :members:
   :undoc-members:

.. py:class:: DeploymentKind

   The deployment method that manages the pipeline:
   - BUNDLE: The pipeline is managed by a Databricks Asset Bundle.

   .. py:attribute:: BUNDLE
      :value: "BUNDLE"

.. autoclass:: EditPipelineResponse
   :members:
   :undoc-members:

.. autoclass:: ErrorDetail
   :members:
   :undoc-members:

.. py:class:: EventLevel

   The severity level of the event.

   .. py:attribute:: ERROR
      :value: "ERROR"

   .. py:attribute:: INFO
      :value: "INFO"

   .. py:attribute:: METRICS
      :value: "METRICS"

   .. py:attribute:: WARN
      :value: "WARN"

.. autoclass:: EventLogSpec
   :members:
   :undoc-members:

.. autoclass:: FileFilter
   :members:
   :undoc-members:

.. autoclass:: FileIngestionOptions
   :members:
   :undoc-members:

.. py:class:: FileIngestionOptionsFileFormat

   .. py:attribute:: AVRO
      :value: "AVRO"

   .. py:attribute:: BINARYFILE
      :value: "BINARYFILE"

   .. py:attribute:: CSV
      :value: "CSV"

   .. py:attribute:: EXCEL
      :value: "EXCEL"

   .. py:attribute:: JSON
      :value: "JSON"

   .. py:attribute:: ORC
      :value: "ORC"

   .. py:attribute:: PARQUET
      :value: "PARQUET"

   .. py:attribute:: XML
      :value: "XML"

.. py:class:: FileIngestionOptionsSchemaEvolutionMode

   Based on https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema#how-does-auto-loader-schema-evolution-work

   .. py:attribute:: ADD_NEW_COLUMNS
      :value: "ADD_NEW_COLUMNS"

   .. py:attribute:: ADD_NEW_COLUMNS_WITH_TYPE_WIDENING
      :value: "ADD_NEW_COLUMNS_WITH_TYPE_WIDENING"

   .. py:attribute:: FAIL_ON_NEW_COLUMNS
      :value: "FAIL_ON_NEW_COLUMNS"

   .. py:attribute:: NONE
      :value: "NONE"

   .. py:attribute:: RESCUE
      :value: "RESCUE"

.. autoclass:: FileLibrary
   :members:
   :undoc-members:

.. autoclass:: Filters
   :members:
   :undoc-members:

.. autoclass:: Flow
   :members:
   :undoc-members:

.. py:class:: FlowType

   .. py:attribute:: APPEND
      :value: "APPEND"

   .. py:attribute:: CHANGE
      :value: "CHANGE"

   .. py:attribute:: COMPLETE
      :value: "COMPLETE"

   .. py:attribute:: INCREMENTAL
      :value: "INCREMENTAL"

   .. py:attribute:: MATERIALIZED_VIEW
      :value: "MATERIALIZED_VIEW"

   .. py:attribute:: REPLACE_WHERE
      :value: "REPLACE_WHERE"

   .. py:attribute:: SNAPSHOT_CHANGE
      :value: "SNAPSHOT_CHANGE"

   .. py:attribute:: UNKNOWN
      :value: "UNKNOWN"

   .. py:attribute:: UPDATE
      :value: "UPDATE"

   .. py:attribute:: VIEW
      :value: "VIEW"

.. autoclass:: GetPipelinePermissionLevelsResponse
   :members:
   :undoc-members:

.. autoclass:: GetPipelineResponse
   :members:
   :undoc-members:

.. py:class:: GetPipelineResponseHealth

   The health of a pipeline.

   .. py:attribute:: HEALTHY
      :value: "HEALTHY"

   .. py:attribute:: UNHEALTHY
      :value: "UNHEALTHY"

.. autoclass:: GetUpdateResponse
   :members:
   :undoc-members:

.. autoclass:: GoogleAdsConfig
   :members:
   :undoc-members:

.. autoclass:: GoogleAdsCustomReportOptions
   :members:
   :undoc-members:

.. autoclass:: GoogleAdsOptions
   :members:
   :undoc-members:

.. autoclass:: GoogleDriveOptions
   :members:
   :undoc-members:

.. py:class:: GoogleDriveOptionsGoogleDriveEntityType

   .. py:attribute:: FILE
      :value: "FILE"

   .. py:attribute:: FILE_METADATA
      :value: "FILE_METADATA"

   .. py:attribute:: PERMISSION
      :value: "PERMISSION"

.. autoclass:: GraphElement
   :members:
   :undoc-members:

.. autoclass:: IngestionConfig
   :members:
   :undoc-members:

.. autoclass:: IngestionGatewayPipelineDefinition
   :members:
   :undoc-members:

.. autoclass:: IngestionPipelineDefinition
   :members:
   :undoc-members:

.. autoclass:: IngestionPipelineDefinitionFanoutOptions
   :members:
   :undoc-members:

.. autoclass:: IngestionPipelineDefinitionTableSpecificConfigQueryBasedConnectorConfig
   :members:
   :undoc-members:

.. autoclass:: IngestionPipelineDefinitionWorkdayReportParameters
   :members:
   :undoc-members:

.. autoclass:: IngestionPipelineDefinitionWorkdayReportParametersQueryKeyValue
   :members:
   :undoc-members:

.. py:class:: IngestionSourceType

   Type of source system that a managed ingestion pipeline reads from.

   .. py:attribute:: ADOBE_ANALYTICS
      :value: "ADOBE_ANALYTICS"

   .. py:attribute:: BIGQUERY
      :value: "BIGQUERY"

   .. py:attribute:: CONFLUENCE
      :value: "CONFLUENCE"

   .. py:attribute:: DYNAMICS365
      :value: "DYNAMICS365"

   .. py:attribute:: FOREIGN_CATALOG
      :value: "FOREIGN_CATALOG"

   .. py:attribute:: GA4_RAW_DATA
      :value: "GA4_RAW_DATA"

   .. py:attribute:: GOOGLE_ADS
      :value: "GOOGLE_ADS"

   .. py:attribute:: GOOGLE_DRIVE
      :value: "GOOGLE_DRIVE"

   .. py:attribute:: JIRA
      :value: "JIRA"

   .. py:attribute:: MANAGED_POSTGRESQL
      :value: "MANAGED_POSTGRESQL"

   .. py:attribute:: META_MARKETING
      :value: "META_MARKETING"

   .. py:attribute:: MYSQL
      :value: "MYSQL"

   .. py:attribute:: NETSUITE
      :value: "NETSUITE"

   .. py:attribute:: ONEDRIVE
      :value: "ONEDRIVE"

   .. py:attribute:: ORACLE
      :value: "ORACLE"

   .. py:attribute:: OUTLOOK
      :value: "OUTLOOK"

   .. py:attribute:: POSTGRESQL
      :value: "POSTGRESQL"

   .. py:attribute:: RABBITMQ
      :value: "RABBITMQ"

   .. py:attribute:: SALESFORCE
      :value: "SALESFORCE"

   .. py:attribute:: SERVICENOW
      :value: "SERVICENOW"

   .. py:attribute:: SHAREPOINT
      :value: "SHAREPOINT"

   .. py:attribute:: SMARTSHEET
      :value: "SMARTSHEET"

   .. py:attribute:: SQLSERVER
      :value: "SQLSERVER"

   .. py:attribute:: TERADATA
      :value: "TERADATA"

   .. py:attribute:: TIKTOK_ADS
      :value: "TIKTOK_ADS"

   .. py:attribute:: WORKDAY_RAAS
      :value: "WORKDAY_RAAS"

   .. py:attribute:: ZENDESK
      :value: "ZENDESK"

.. autoclass:: JiraConnectorOptions
   :members:
   :undoc-members:

.. autoclass:: JsonTransformerOptions
   :members:
   :undoc-members:

.. autoclass:: KafkaOptions
   :members:
   :undoc-members:

.. autoclass:: LinkedInAdsOptions
   :members:
   :undoc-members:

.. autoclass:: LinkedInAdsOptionsLinkedInAdsCustomReportOptions
   :members:
   :undoc-members:

.. py:class:: LinkedInAdsOptionsLinkedInAdsCustomReportOptionsLinkedInAdsEntityGranularity

   Entity pivot to group by.

   .. py:attribute:: CAMPAIGN
      :value: "CAMPAIGN"

   .. py:attribute:: CAMPAIGN_GROUP
      :value: "CAMPAIGN_GROUP"

   .. py:attribute:: CREATIVE
      :value: "CREATIVE"

.. py:class:: LinkedInAdsOptionsLinkedInAdsCustomReportOptionsLinkedInAdsFinder

   adAnalytics finder. Determines call shape, valid pivots, and metric requirements.

   .. py:attribute:: ANALYTICS
      :value: "ANALYTICS"

   .. py:attribute:: ATTRIBUTED_REVENUE_METRICS
      :value: "ATTRIBUTED_REVENUE_METRICS"

   .. py:attribute:: STATISTICS
      :value: "STATISTICS"

.. py:class:: LinkedInAdsOptionsLinkedInAdsCustomReportOptionsLinkedInAdsTimeGranularity

   Time aggregation. Used by analytics/statistics; ignored for attributedRevenueMetrics. Defaults to DAILY when unspecified.

   .. py:attribute:: ALL
      :value: "ALL"

   .. py:attribute:: DAILY
      :value: "DAILY"

   .. py:attribute:: MONTHLY
      :value: "MONTHLY"

   .. py:attribute:: YEARLY
      :value: "YEARLY"

.. autoclass:: ListGraphElementsResponse
   :members:
   :undoc-members:

.. autoclass:: ListPipelineEventsResponse
   :members:
   :undoc-members:

.. autoclass:: ListPipelinesResponse
   :members:
   :undoc-members:

.. autoclass:: ListUpdatesResponse
   :members:
   :undoc-members:

.. autoclass:: ManualTrigger
   :members:
   :undoc-members:

.. autoclass:: MarketoOptions
   :members:
   :undoc-members:

.. py:class:: MaturityLevel

   Maturity level for EventDetails.

   .. py:attribute:: DEPRECATED
      :value: "DEPRECATED"

   .. py:attribute:: EVOLVING
      :value: "EVOLVING"

   .. py:attribute:: STABLE
      :value: "STABLE"

.. autoclass:: MetaMarketingOptions
   :members:
   :undoc-members:

.. autoclass:: MetaMarketingOptionsMetaMarketingCustomReportOptions
   :members:
   :undoc-members:

.. autoclass:: NotebookLibrary
   :members:
   :undoc-members:

.. autoclass:: Notifications
   :members:
   :undoc-members:

.. autoclass:: OneDriveOptions
   :members:
   :undoc-members:

.. py:class:: OneDriveOptionsOneDriveEntityType

   The type of OneDrive entity to ingest.

   .. py:attribute:: FILE
      :value: "FILE"

   .. py:attribute:: FILE_METADATA
      :value: "FILE_METADATA"

.. autoclass:: OperationTimeWindow
   :members:
   :undoc-members:

.. autoclass:: Origin
   :members:
   :undoc-members:

.. py:class:: OutlookAttachmentMode

   Attachment behavior mode for Outlook ingestion

   .. py:attribute:: ALL
      :value: "ALL"

   .. py:attribute:: INLINE_ONLY
      :value: "INLINE_ONLY"

   .. py:attribute:: NONE
      :value: "NONE"

   .. py:attribute:: NON_INLINE_ONLY
      :value: "NON_INLINE_ONLY"

.. py:class:: OutlookBodyFormat

   Body format for Outlook email content

   .. py:attribute:: TEXT_HTML
      :value: "TEXT_HTML"

   .. py:attribute:: TEXT_PLAIN
      :value: "TEXT_PLAIN"

.. autoclass:: OutlookOptions
   :members:
   :undoc-members:

.. py:class:: ParseMode

   Determines how errors encountered while deserializing records are handled.

   .. py:attribute:: FAILFAST
      :value: "FAILFAST"

   .. py:attribute:: PERMISSIVE
      :value: "PERMISSIVE"

.. autoclass:: PathPattern
   :members:
   :undoc-members:

.. autoclass:: PipelineAccessControlRequest
   :members:
   :undoc-members:

.. autoclass:: PipelineAccessControlResponse
   :members:
   :undoc-members:

.. autoclass:: PipelineCluster
   :members:
   :undoc-members:

.. autoclass:: PipelineClusterAutoscale
   :members:
   :undoc-members:

.. py:class:: PipelineClusterAutoscaleMode

   Databricks Enhanced Autoscaling optimizes cluster utilization by automatically allocating cluster resources based on workload volume, with minimal impact to the data processing latency of your pipelines. Enhanced Autoscaling is available for ``updates`` clusters only. The legacy autoscaling feature is used for ``maintenance`` clusters.

   .. py:attribute:: ENHANCED
      :value: "ENHANCED"

   .. py:attribute:: LEGACY
      :value: "LEGACY"

.. autoclass:: PipelineDeployment
   :members:
   :undoc-members:

.. autoclass:: PipelineEvent
   :members:
   :undoc-members:

.. autoclass:: PipelineLibrary
   :members:
   :undoc-members:

.. autoclass:: PipelinePermission
   :members:
   :undoc-members:

.. py:class:: PipelinePermissionLevel

   Permission level. ``CAN_EDIT`` is supported only for pipelines stored in folders.

   .. py:attribute:: CAN_EDIT
      :value: "CAN_EDIT"

   .. py:attribute:: CAN_MANAGE
      :value: "CAN_MANAGE"

   .. py:attribute:: CAN_RUN
      :value: "CAN_RUN"

   .. py:attribute:: CAN_VIEW
      :value: "CAN_VIEW"

   .. py:attribute:: IS_OWNER
      :value: "IS_OWNER"

.. autoclass:: PipelinePermissions
   :members:
   :undoc-members:

.. autoclass:: PipelinePermissionsDescription
   :members:
   :undoc-members:

.. autoclass:: PipelineSpec
   :members:
   :undoc-members:

.. py:class:: PipelineState

   The pipeline state.

   .. py:attribute:: DELETED
      :value: "DELETED"

   .. py:attribute:: DEPLOYING
      :value: "DEPLOYING"

   .. py:attribute:: FAILED
      :value: "FAILED"

   .. py:attribute:: IDLE
      :value: "IDLE"

   .. py:attribute:: RECOVERING
      :value: "RECOVERING"

   .. py:attribute:: RESETTING
      :value: "RESETTING"

   .. py:attribute:: RUNNING
      :value: "RUNNING"

   .. py:attribute:: STARTING
      :value: "STARTING"

   .. py:attribute:: STOPPING
      :value: "STOPPING"

.. autoclass:: PipelineStateInfo
   :members:
   :undoc-members:

.. py:class:: PipelineStateInfoHealth

   The health of a pipeline.

   .. py:attribute:: HEALTHY
      :value: "HEALTHY"

   .. py:attribute:: UNHEALTHY
      :value: "UNHEALTHY"

.. autoclass:: PipelineTestEnvironment
   :members:
   :undoc-members:

.. autoclass:: PipelineTestOptions
   :members:
   :undoc-members:

.. autoclass:: PipelineTestSource
   :members:
   :undoc-members:

.. autoclass:: PipelineTesting
   :members:
   :undoc-members:

.. autoclass:: PipelineTrigger
   :members:
   :undoc-members:

.. autoclass:: PipelinesEnvironment
   :members:
   :undoc-members:

.. autoclass:: PostgresCatalogConfig
   :members:
   :undoc-members:

.. autoclass:: PostgresSlotConfig
   :members:
   :undoc-members:

.. autoclass:: ProtobufTransformerOptions
   :members:
   :undoc-members:

.. py:class:: PublishingMode

   Enum representing the publishing mode of a pipeline.

   .. py:attribute:: DEFAULT_PUBLISHING_MODE
      :value: "DEFAULT_PUBLISHING_MODE"

   .. py:attribute:: LEGACY_PUBLISHING_MODE
      :value: "LEGACY_PUBLISHING_MODE"

.. autoclass:: RabbitmqOptions
   :members:
   :undoc-members:

.. autoclass:: RedditAdsOptions
   :members:
   :undoc-members:

.. autoclass:: RedditAdsOptionsRedditAdsCustomReportOptions
   :members:
   :undoc-members:

.. py:class:: RepairAction

   Action to be executed for repairing a broken destination table.

   .. py:attribute:: RECONCILE_COMPLETE_SNAPSHOT
      :value: "RECONCILE_COMPLETE_SNAPSHOT"

   .. py:attribute:: RECONCILE_COMPLETE_SNAPSHOT_AND_REPOSITION_CURSOR
      :value: "RECONCILE_COMPLETE_SNAPSHOT_AND_REPOSITION_CURSOR"

   .. py:attribute:: REPOSITION_CURSOR
      :value: "REPOSITION_CURSOR"

.. autoclass:: RepairRequest
   :members:
   :undoc-members:

.. autoclass:: ReplaceWhereOverride
   :members:
   :undoc-members:

.. autoclass:: ReportSpec
   :members:
   :undoc-members:

.. autoclass:: RepositionCursorParams
   :members:
   :undoc-members:

.. py:class:: RepositionCursorParamsRepositionCursorStrategy

   Strategy for choosing the new CDC cursor position.

   .. py:attribute:: LATEST_AVAILABLE
      :value: "LATEST_AVAILABLE"

.. autoclass:: RestartWindow
   :members:
   :undoc-members:

.. autoclass:: RewindDatasetSpec
   :members:
   :undoc-members:

.. autoclass:: RewindSpec
   :members:
   :undoc-members:

.. autoclass:: RunAs
   :members:
   :undoc-members:

.. autoclass:: SchemaRegistryConfig
   :members:
   :undoc-members:

.. autoclass:: SchemaSpec
   :members:
   :undoc-members:

.. autoclass:: Sequencing
   :members:
   :undoc-members:

.. autoclass:: SerializedException
   :members:
   :undoc-members:

.. autoclass:: SharepointOptions
   :members:
   :undoc-members:

.. py:class:: SharepointOptionsSharepointEntityType

   .. py:attribute:: FILE
      :value: "FILE"

   .. py:attribute:: FILE_METADATA
      :value: "FILE_METADATA"

   .. py:attribute:: LIST
      :value: "LIST"

   .. py:attribute:: PERMISSION
      :value: "PERMISSION"

.. autoclass:: Sink
   :members:
   :undoc-members:

.. autoclass:: SmartsheetOptions
   :members:
   :undoc-members:

.. autoclass:: SourceCatalogConfig
   :members:
   :undoc-members:

.. autoclass:: SourceConfig
   :members:
   :undoc-members:

.. autoclass:: StackFrame
   :members:
   :undoc-members:

.. py:class:: StartUpdateCause

   What triggered this update.

   .. py:attribute:: API_CALL
      :value: "API_CALL"

   .. py:attribute:: INFRASTRUCTURE_MAINTENANCE
      :value: "INFRASTRUCTURE_MAINTENANCE"

   .. py:attribute:: JOB_TASK
      :value: "JOB_TASK"

   .. py:attribute:: RETRY_ON_FAILURE
      :value: "RETRY_ON_FAILURE"

   .. py:attribute:: SCHEMA_CHANGE
      :value: "SCHEMA_CHANGE"

   .. py:attribute:: SERVICE_UPGRADE
      :value: "SERVICE_UPGRADE"

   .. py:attribute:: USER_ACTION
      :value: "USER_ACTION"

.. autoclass:: StartUpdateResponse
   :members:
   :undoc-members:

.. autoclass:: StopPipelineResponse
   :members:
   :undoc-members:

.. autoclass:: TableSpec
   :members:
   :undoc-members:

.. autoclass:: TableSpecificConfig
   :members:
   :undoc-members:

.. py:class:: TableSpecificConfigScdType

   The SCD type to use to ingest the table.

   .. py:attribute:: APPEND_ONLY
      :value: "APPEND_ONLY"

   .. py:attribute:: SCD_TYPE_1
      :value: "SCD_TYPE_1"

   .. py:attribute:: SCD_TYPE_2
      :value: "SCD_TYPE_2"

.. autoclass:: TikTokAdsOptions
   :members:
   :undoc-members:

.. autoclass:: TikTokAdsOptionsTikTokAdsCustomReportOptions
   :members:
   :undoc-members:

.. py:class:: TikTokAdsOptionsTikTokDataLevel

   Data level for TikTok Ads report aggregation.

   .. py:attribute:: AUCTION_AD
      :value: "AUCTION_AD"

   .. py:attribute:: AUCTION_ADGROUP
      :value: "AUCTION_ADGROUP"

   .. py:attribute:: AUCTION_ADVERTISER
      :value: "AUCTION_ADVERTISER"

   .. py:attribute:: AUCTION_CAMPAIGN
      :value: "AUCTION_CAMPAIGN"

.. py:class:: TikTokAdsOptionsTikTokReportType

   Report type for TikTok Ads API.

   .. py:attribute:: AUDIENCE
      :value: "AUDIENCE"

   .. py:attribute:: BASIC
      :value: "BASIC"

   .. py:attribute:: BUSINESS_CENTER
      :value: "BUSINESS_CENTER"

   .. py:attribute:: DSA
      :value: "DSA"

   .. py:attribute:: GMV_MAX
      :value: "GMV_MAX"

   .. py:attribute:: PLAYABLE_AD
      :value: "PLAYABLE_AD"

.. autoclass:: Transformer
   :members:
   :undoc-members:

.. py:class:: TransformerFormat

   .. py:attribute:: AVRO
      :value: "AVRO"

   .. py:attribute:: JSON
      :value: "JSON"

   .. py:attribute:: PROTOBUF
      :value: "PROTOBUF"

   .. py:attribute:: STRING
      :value: "STRING"

.. autoclass:: Truncation
   :members:
   :undoc-members:

.. autoclass:: TruncationTruncationDetail
   :members:
   :undoc-members:

.. autoclass:: UpdateInfo
   :members:
   :undoc-members:

.. py:class:: UpdateInfoCause

   What triggered this update.

   .. py:attribute:: API_CALL
      :value: "API_CALL"

   .. py:attribute:: INFRASTRUCTURE_MAINTENANCE
      :value: "INFRASTRUCTURE_MAINTENANCE"

   .. py:attribute:: JOB_TASK
      :value: "JOB_TASK"

   .. py:attribute:: RETRY_ON_FAILURE
      :value: "RETRY_ON_FAILURE"

   .. py:attribute:: SCHEMA_CHANGE
      :value: "SCHEMA_CHANGE"

   .. py:attribute:: SERVICE_UPGRADE
      :value: "SERVICE_UPGRADE"

   .. py:attribute:: USER_ACTION
      :value: "USER_ACTION"

.. py:class:: UpdateInfoState

   The update state.

   .. py:attribute:: CANCELED
      :value: "CANCELED"

   .. py:attribute:: COMPLETED
      :value: "COMPLETED"

   .. py:attribute:: CREATED
      :value: "CREATED"

   .. py:attribute:: FAILED
      :value: "FAILED"

   .. py:attribute:: INITIALIZING
      :value: "INITIALIZING"

   .. py:attribute:: QUEUED
      :value: "QUEUED"

   .. py:attribute:: RESETTING
      :value: "RESETTING"

   .. py:attribute:: RUNNING
      :value: "RUNNING"

   .. py:attribute:: SETTING_UP_TABLES
      :value: "SETTING_UP_TABLES"

   .. py:attribute:: STOPPING
      :value: "STOPPING"

   .. py:attribute:: WAITING_FOR_RESOURCES
      :value: "WAITING_FOR_RESOURCES"

.. py:class:: UpdateMode

   .. py:attribute:: CONTINUOUS
      :value: "CONTINUOUS"

   .. py:attribute:: DEFAULT
      :value: "DEFAULT"

.. autoclass:: UpdateStateInfo
   :members:
   :undoc-members:

.. py:class:: UpdateStateInfoState

   The update state.

   .. py:attribute:: CANCELED
      :value: "CANCELED"

   .. py:attribute:: COMPLETED
      :value: "COMPLETED"

   .. py:attribute:: CREATED
      :value: "CREATED"

   .. py:attribute:: FAILED
      :value: "FAILED"

   .. py:attribute:: INITIALIZING
      :value: "INITIALIZING"

   .. py:attribute:: QUEUED
      :value: "QUEUED"

   .. py:attribute:: RESETTING
      :value: "RESETTING"

   .. py:attribute:: RUNNING
      :value: "RUNNING"

   .. py:attribute:: SETTING_UP_TABLES
      :value: "SETTING_UP_TABLES"

   .. py:attribute:: STOPPING
      :value: "STOPPING"

   .. py:attribute:: WAITING_FOR_RESOURCES
      :value: "WAITING_FOR_RESOURCES"

.. autoclass:: ZendeskSupportOptions
   :members:
   :undoc-members:
