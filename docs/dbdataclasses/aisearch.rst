AISearch
========

These dataclasses are used in the SDK to represent API requests and responses for services in the ``databricks.sdk.service.aisearch`` module.

.. py:currentmodule:: databricks.sdk.service.aisearch
.. autoclass:: ColumnInfo
   :members:
   :undoc-members:

.. autoclass:: CustomTag
   :members:
   :undoc-members:

.. autoclass:: DataModificationResult
   :members:
   :undoc-members:

.. py:class:: DataModificationStatus

   Overall outcome of a data-plane upsert or delete. Mirrors the legacy ``databricks.brickindexscheduler.UpsertDeleteDataStatus`` value-for-value.

   .. py:attribute:: FAILURE
      :value: "FAILURE"

   .. py:attribute:: PARTIAL_SUCCESS
      :value: "PARTIAL_SUCCESS"

   .. py:attribute:: SUCCESS
      :value: "SUCCESS"

.. autoclass:: DeltaSyncIndexSpec
   :members:
   :undoc-members:

.. autoclass:: DirectAccessIndexSpec
   :members:
   :undoc-members:

.. autoclass:: EmbeddingSourceColumn
   :members:
   :undoc-members:

.. autoclass:: EmbeddingVectorColumn
   :members:
   :undoc-members:

.. autoclass:: Endpoint
   :members:
   :undoc-members:

.. autoclass:: EndpointGuidance
   :members:
   :undoc-members:

.. autoclass:: EndpointMetric
   :members:
   :undoc-members:

.. autoclass:: EndpointMetricLabel
   :members:
   :undoc-members:

.. autoclass:: EndpointMetricPoint
   :members:
   :undoc-members:

.. autoclass:: EndpointMetricSeries
   :members:
   :undoc-members:

.. autoclass:: EndpointScalingInfo
   :members:
   :undoc-members:

.. py:class:: EndpointScalingInfoDelayReason

   Reason an in-progress scaling change is delayed.

   .. py:attribute:: CAPACITY_UNAVAILABLE
      :value: "CAPACITY_UNAVAILABLE"

   .. py:attribute:: SCALE_DOWN_BLOCKED
      :value: "SCALE_DOWN_BLOCKED"

   .. py:attribute:: TAKING_LONGER_THAN_EXPECTED
      :value: "TAKING_LONGER_THAN_EXPECTED"

.. py:class:: EndpointScalingInfoPhase

   Phase of an in-progress scaling change.

   .. py:attribute:: ADJUSTING_CAPACITY
      :value: "ADJUSTING_CAPACITY"

   .. py:attribute:: ESTIMATING
      :value: "ESTIMATING"

   .. py:attribute:: FINALIZING
      :value: "FINALIZING"

   .. py:attribute:: INITIALIZING_INDEX
      :value: "INITIALIZING_INDEX"

.. autoclass:: EndpointStatus
   :members:
   :undoc-members:

.. py:class:: EndpointStatusState

   Lifecycle state of an AI Search endpoint, used by both Standard and Storage Optimized SKUs.

   .. py:attribute:: DELETED
      :value: "DELETED"

   .. py:attribute:: OFFLINE
      :value: "OFFLINE"

   .. py:attribute:: ONLINE
      :value: "ONLINE"

   .. py:attribute:: PROVISIONING
      :value: "PROVISIONING"

   .. py:attribute:: RED_STATE
      :value: "RED_STATE"

   .. py:attribute:: STARTING
      :value: "STARTING"

   .. py:attribute:: STOPPED
      :value: "STOPPED"

   .. py:attribute:: STOPPING
      :value: "STOPPING"

   .. py:attribute:: YELLOW_STATE
      :value: "YELLOW_STATE"

.. autoclass:: EndpointThroughputInfo
   :members:
   :undoc-members:

.. py:class:: EndpointType

   Type of endpoint.

   .. py:attribute:: STANDARD
      :value: "STANDARD"

   .. py:attribute:: STORAGE_OPTIMIZED
      :value: "STORAGE_OPTIMIZED"

.. autoclass:: EndpointWarning
   :members:
   :undoc-members:

.. autoclass:: FacetResultData
   :members:
   :undoc-members:

.. py:class:: GuidanceType

   Type of guidance that can apply to an endpoint.

   .. py:attribute:: EDUCATION
      :value: "EDUCATION"

   .. py:attribute:: EMBEDDING_BOTTLENECK
      :value: "EMBEDDING_BOTTLENECK"

   .. py:attribute:: EXPENSIVE_QUERY_SHAPE
      :value: "EXPENSIVE_QUERY_SHAPE"

   .. py:attribute:: NEAR_TARGET_QPS
      :value: "NEAR_TARGET_QPS"

   .. py:attribute:: PAT_AUTH
      :value: "PAT_AUTH"

   .. py:attribute:: RAISE_TARGET_QPS
      :value: "RAISE_TARGET_QPS"

   .. py:attribute:: REDUCE_TARGET_QPS
      :value: "REDUCE_TARGET_QPS"

   .. py:attribute:: TARGET_QPS_NOT_SET
      :value: "TARGET_QPS_NOT_SET"

   .. py:attribute:: WORKSPACE_ROUTE_LIMIT
      :value: "WORKSPACE_ROUTE_LIMIT"

.. autoclass:: Index
   :members:
   :undoc-members:

.. autoclass:: IndexStatus
   :members:
   :undoc-members:

.. py:class:: IndexStatusState

   Detailed lifecycle state of the index.

   .. py:attribute:: DOWNLOADING
      :value: "DOWNLOADING"

   .. py:attribute:: OFFLINE
      :value: "OFFLINE"

   .. py:attribute:: OFFLINE_FAILED
      :value: "OFFLINE_FAILED"

   .. py:attribute:: ONLINE
      :value: "ONLINE"

   .. py:attribute:: ONLINE_CONTINUOUS_UPDATE
      :value: "ONLINE_CONTINUOUS_UPDATE"

   .. py:attribute:: ONLINE_DIRECT_ACCESS
      :value: "ONLINE_DIRECT_ACCESS"

   .. py:attribute:: ONLINE_NO_PENDING_UPDATE
      :value: "ONLINE_NO_PENDING_UPDATE"

   .. py:attribute:: ONLINE_PIPELINE_FAILED
      :value: "ONLINE_PIPELINE_FAILED"

   .. py:attribute:: ONLINE_TRIGGERED_UPDATE
      :value: "ONLINE_TRIGGERED_UPDATE"

   .. py:attribute:: ONLINE_UPDATING_PIPELINE_RESOURCES
      :value: "ONLINE_UPDATING_PIPELINE_RESOURCES"

   .. py:attribute:: PROVISIONING
      :value: "PROVISIONING"

   .. py:attribute:: PROVISIONING_ENDPOINT
      :value: "PROVISIONING_ENDPOINT"

   .. py:attribute:: PROVISIONING_INDEX
      :value: "PROVISIONING_INDEX"

   .. py:attribute:: PROVISIONING_INITIAL_SNAPSHOT
      :value: "PROVISIONING_INITIAL_SNAPSHOT"

   .. py:attribute:: PROVISIONING_PIPELINE_RESOURCES
      :value: "PROVISIONING_PIPELINE_RESOURCES"

.. py:class:: IndexSubtype

   The subtype of the AI Search index, determining the indexing and retrieval strategy.
   - ``VECTOR``: Not a supported create value — do not select it. Use ``HYBRID`` (vector + hybrid search) or ``FULL_TEXT`` (full-text only). It is the proto2 default (``= 0``) solely to mirror the legacy ``index_v2.proto`` enum value-for-value; it is not an offered index subtype. - ``FULL_TEXT``: An index that uses full-text search without vector embeddings. - ``HYBRID``: An index that uses vector embeddings for similarity search and hybrid search.

   .. py:attribute:: FULL_TEXT
      :value: "FULL_TEXT"

   .. py:attribute:: HYBRID
      :value: "HYBRID"

   .. py:attribute:: VECTOR
      :value: "VECTOR"

.. py:class:: IndexType

   There are 2 types of AI Search indexes:
   - ``DELTA_SYNC``: An index that automatically syncs with a source Delta Table, automatically and incrementally updating the index as the underlying data in the Delta Table changes. - ``DIRECT_ACCESS``: An index that supports direct read and write of vectors and metadata through our REST and SDK APIs. With this model, the user manages index updates.

   .. py:attribute:: DELTA_SYNC
      :value: "DELTA_SYNC"

   .. py:attribute:: DIRECT_ACCESS
      :value: "DIRECT_ACCESS"

.. autoclass:: ListEndpointsResponse
   :members:
   :undoc-members:

.. autoclass:: ListIndexesResponse
   :members:
   :undoc-members:

.. autoclass:: MetricsEndpointResponse
   :members:
   :undoc-members:

.. py:class:: PipelineType

   Pipeline execution mode for a Delta Sync index. Required on create for Delta Sync indexes; the legacy backend rejects an unset value with INVALID_PARAMETER_VALUE.
   - ``TRIGGERED``: the pipeline stops after refreshing the source table once, using the data available when the update started. - ``CONTINUOUS``: the pipeline processes new data as it arrives in the source table to keep the index fresh.

   .. py:attribute:: CONTINUOUS
      :value: "CONTINUOUS"

   .. py:attribute:: TRIGGERED
      :value: "TRIGGERED"

.. autoclass:: QueryIndexResponse
   :members:
   :undoc-members:

.. autoclass:: RemoveDataResponse
   :members:
   :undoc-members:

.. autoclass:: RerankerConfig
   :members:
   :undoc-members:

.. py:class:: RerankerConfigModelType

   How the ``model`` field is interpreted.

   .. py:attribute:: MODEL_TYPE_BASE
      :value: "MODEL_TYPE_BASE"

   .. py:attribute:: MODEL_TYPE_FINETUNED
      :value: "MODEL_TYPE_FINETUNED"

.. autoclass:: RerankerConfigRerankerParameters
   :members:
   :undoc-members:

.. autoclass:: ResultData
   :members:
   :undoc-members:

.. autoclass:: ResultManifest
   :members:
   :undoc-members:

.. py:class:: ScalingChangeState

   State of the most recent scaling change request for a Standard endpoint.

   .. py:attribute:: SCALING_CHANGE_APPLIED
      :value: "SCALING_CHANGE_APPLIED"

   .. py:attribute:: SCALING_CHANGE_IN_PROGRESS
      :value: "SCALING_CHANGE_IN_PROGRESS"

   .. py:attribute:: SCALING_CHANGE_UNSPECIFIED
      :value: "SCALING_CHANGE_UNSPECIFIED"

.. autoclass:: ScanIndexResponse
   :members:
   :undoc-members:

.. autoclass:: SyncIndexResponse
   :members:
   :undoc-members:

.. autoclass:: TargetQpsIncreaseRecommendation
   :members:
   :undoc-members:

.. py:class:: TargetQpsIncreaseRecommendationLimit

   Why the suggestion stops short of the traffic, or why there is none.

   .. py:attribute:: AT_MAX_TARGET_QPS
      :value: "AT_MAX_TARGET_QPS"

   .. py:attribute:: CAPACITY_LIMIT
      :value: "CAPACITY_LIMIT"

   .. py:attribute:: MAX_TARGET_QPS
      :value: "MAX_TARGET_QPS"

   .. py:attribute:: STEP_LIMIT
      :value: "STEP_LIMIT"

.. autoclass:: TargetQpsRecommendation
   :members:
   :undoc-members:

.. py:class:: TargetQpsRecommendationRecommendationLevel

   Severity of a Target QPS recommendation.

   .. py:attribute:: INFO
      :value: "INFO"

   .. py:attribute:: WARNING
      :value: "WARNING"

.. py:class:: ThroughputChangeRequestState

   State of the most recent throughput change request issued against a Storage Optimized endpoint. Surfaced on ``EndpointThroughputInfo.change_request_state``.

   .. py:attribute:: CHANGE_ADJUSTED
      :value: "CHANGE_ADJUSTED"

   .. py:attribute:: CHANGE_FAILED
      :value: "CHANGE_FAILED"

   .. py:attribute:: CHANGE_IN_PROGRESS
      :value: "CHANGE_IN_PROGRESS"

   .. py:attribute:: CHANGE_REACHED_MAXIMUM
      :value: "CHANGE_REACHED_MAXIMUM"

   .. py:attribute:: CHANGE_REACHED_MINIMUM
      :value: "CHANGE_REACHED_MINIMUM"

   .. py:attribute:: CHANGE_SUCCESS
      :value: "CHANGE_SUCCESS"

.. autoclass:: UpsertDataResponse
   :members:
   :undoc-members:

.. py:class:: WarningStatusCode

   Status code categorizing an advisory warning surfaced on an AI Search endpoint.

   .. py:attribute:: ENDPOINT_HAS_INDEX_WITHOUT_OPTIMIZED_ROUTE
      :value: "ENDPOINT_HAS_INDEX_WITHOUT_OPTIMIZED_ROUTE"

   .. py:attribute:: ENDPOINT_HAS_MANAGED_INDEX
      :value: "ENDPOINT_HAS_MANAGED_INDEX"
