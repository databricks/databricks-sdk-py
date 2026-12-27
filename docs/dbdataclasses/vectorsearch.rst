AI Search (Vector Search API)
=============================

These dataclasses are used in the SDK to represent API requests and responses for services in the ``databricks.sdk.service.vectorsearch`` module.

.. py:currentmodule:: databricks.sdk.service.vectorsearch
.. autoclass:: ColumnInfo
   :members:
   :undoc-members:

.. autoclass:: CustomTag
   :members:
   :undoc-members:

.. autoclass:: DeleteDataResult
   :members:
   :undoc-members:

.. py:class:: DeleteDataStatus

   .. py:attribute:: FAILURE
      :value: "FAILURE"

   .. py:attribute:: PARTIAL_SUCCESS
      :value: "PARTIAL_SUCCESS"

   .. py:attribute:: SUCCESS
      :value: "SUCCESS"

.. autoclass:: DeleteDataVectorIndexResponse
   :members:
   :undoc-members:

.. autoclass:: DeleteEndpointResponse
   :members:
   :undoc-members:

.. autoclass:: DeleteIndexResponse
   :members:
   :undoc-members:

.. autoclass:: DeltaSyncVectorIndexSpecRequest
   :members:
   :undoc-members:

.. autoclass:: DeltaSyncVectorIndexSpecResponse
   :members:
   :undoc-members:

.. autoclass:: DirectAccessVectorIndexSpec
   :members:
   :undoc-members:

.. autoclass:: EmbeddingSourceColumn
   :members:
   :undoc-members:

.. autoclass:: EmbeddingVectorColumn
   :members:
   :undoc-members:

.. autoclass:: EndpointInfo
   :members:
   :undoc-members:

.. autoclass:: EndpointScalingInfo
   :members:
   :undoc-members:

.. py:class:: EndpointScalingInfoScalingDelayReason

   Reason an in-progress scaling change is delayed.

   .. py:attribute:: CAPACITY_UNAVAILABLE
      :value: "CAPACITY_UNAVAILABLE"

   .. py:attribute:: SCALE_DOWN_BLOCKED
      :value: "SCALE_DOWN_BLOCKED"

   .. py:attribute:: TAKING_LONGER_THAN_EXPECTED
      :value: "TAKING_LONGER_THAN_EXPECTED"

.. py:class:: EndpointScalingInfoScalingPhase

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

   Current state of the endpoint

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

.. py:class:: EndpointType

   Type of endpoint.

   .. py:attribute:: STANDARD
      :value: "STANDARD"

   .. py:attribute:: STORAGE_OPTIMIZED
      :value: "STORAGE_OPTIMIZED"

.. autoclass:: FacetResultData
   :members:
   :undoc-members:

.. autoclass:: FailedStatus
   :members:
   :undoc-members:

.. autoclass:: GetVectorSearchEndpointPermissionLevelsResponse
   :members:
   :undoc-members:

.. py:class:: IndexStatus

   Lifecycle and ingestion state of an index.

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
   - ``VECTOR``: Not supported. Use ``HYBRID`` instead. - ``FULL_TEXT``: An index that uses full-text search without vector embeddings. - ``HYBRID``: An index that uses vector embeddings for similarity search and hybrid search.

   .. py:attribute:: FULL_TEXT
      :value: "FULL_TEXT"

   .. py:attribute:: HYBRID
      :value: "HYBRID"

   .. py:attribute:: VECTOR
      :value: "VECTOR"

.. autoclass:: ListEndpointResponse
   :members:
   :undoc-members:

.. autoclass:: ListValue
   :members:
   :undoc-members:

.. autoclass:: ListVectorIndexesResponse
   :members:
   :undoc-members:

.. autoclass:: MapStringValueEntry
   :members:
   :undoc-members:

.. autoclass:: Metric
   :members:
   :undoc-members:

.. autoclass:: MetricLabel
   :members:
   :undoc-members:

.. autoclass:: MetricValue
   :members:
   :undoc-members:

.. autoclass:: MetricValues
   :members:
   :undoc-members:

.. autoclass:: MiniVectorIndex
   :members:
   :undoc-members:

.. autoclass:: PatchEndpointBudgetPolicyResponse
   :members:
   :undoc-members:

.. py:class:: PipelineType

   Pipeline execution mode.
   - ``TRIGGERED``: If the pipeline uses the triggered execution mode, the system stops processing after successfully refreshing the source table in the pipeline once, ensuring the table is updated based on the data available when the update started. - ``CONTINUOUS``: If the pipeline uses continuous execution, the pipeline processes new data as it arrives in the source table to keep vector index fresh.

   .. py:attribute:: CONTINUOUS
      :value: "CONTINUOUS"

   .. py:attribute:: TRIGGERED
      :value: "TRIGGERED"

.. autoclass:: QueryVectorIndexResponse
   :members:
   :undoc-members:

.. autoclass:: RerankerConfig
   :members:
   :undoc-members:

.. autoclass:: RerankerConfigRerankerParameters
   :members:
   :undoc-members:

.. autoclass:: ResultData
   :members:
   :undoc-members:

.. autoclass:: ResultManifest
   :members:
   :undoc-members:

.. autoclass:: RetrieveUserVisibleMetricsResponse
   :members:
   :undoc-members:

.. py:class:: ScalingChangeState

   .. py:attribute:: SCALING_CHANGE_APPLIED
      :value: "SCALING_CHANGE_APPLIED"

   .. py:attribute:: SCALING_CHANGE_IN_PROGRESS
      :value: "SCALING_CHANGE_IN_PROGRESS"

   .. py:attribute:: SCALING_CHANGE_UNSPECIFIED
      :value: "SCALING_CHANGE_UNSPECIFIED"

.. autoclass:: ScanVectorIndexResponse
   :members:
   :undoc-members:

.. autoclass:: Struct
   :members:
   :undoc-members:

.. autoclass:: SyncIndexResponse
   :members:
   :undoc-members:

.. autoclass:: UpdateEndpointCustomTagsResponse
   :members:
   :undoc-members:

.. autoclass:: UpsertDataResult
   :members:
   :undoc-members:

.. py:class:: UpsertDataStatus

   .. py:attribute:: FAILURE
      :value: "FAILURE"

   .. py:attribute:: PARTIAL_SUCCESS
      :value: "PARTIAL_SUCCESS"

   .. py:attribute:: SUCCESS
      :value: "SUCCESS"

.. autoclass:: UpsertDataVectorIndexResponse
   :members:
   :undoc-members:

.. autoclass:: Value
   :members:
   :undoc-members:

.. autoclass:: VectorIndex
   :members:
   :undoc-members:

.. autoclass:: VectorIndexStatus
   :members:
   :undoc-members:

.. py:class:: VectorIndexType

   There are 2 types of AI Search indexes:
   - ``DELTA_SYNC``: An index that automatically syncs with a source Delta Table, automatically and incrementally updating the index as the underlying data in the Delta Table changes. - ``DIRECT_ACCESS``: An index that supports direct read and write of vectors and metadata through our REST and SDK APIs. With this model, the user manages index updates.

   .. py:attribute:: DELTA_SYNC
      :value: "DELTA_SYNC"

   .. py:attribute:: DIRECT_ACCESS
      :value: "DIRECT_ACCESS"

.. autoclass:: VectorSearchEndpointAccessControlRequest
   :members:
   :undoc-members:

.. autoclass:: VectorSearchEndpointAccessControlResponse
   :members:
   :undoc-members:

.. autoclass:: VectorSearchEndpointPermission
   :members:
   :undoc-members:

.. py:class:: VectorSearchEndpointPermissionLevel

   Permission level

   .. py:attribute:: CAN_CREATE
      :value: "CAN_CREATE"

   .. py:attribute:: CAN_MANAGE
      :value: "CAN_MANAGE"

   .. py:attribute:: CAN_USE
      :value: "CAN_USE"

.. autoclass:: VectorSearchEndpointPermissions
   :members:
   :undoc-members:

.. autoclass:: VectorSearchEndpointPermissionsDescription
   :members:
   :undoc-members:
