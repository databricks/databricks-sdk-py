``w.feature_engineering``: Feature Engineering
==============================================
.. currentmodule:: databricks.sdk.service.ml

.. py:class:: FeatureEngineeringAPI

    Feature Engineering provides APIs for managing features and materialized features.

    .. py:method:: backfill_features(feature_full_names: List[str], backfill_ranges: List[BackfillRange] [, budget_policy_id: Optional[str], range_mode: Optional[BackfillRangeMode], request_id: Optional[str], tags: Optional[Dict[str, str]]]) -> BackfillFeaturesOperation

        Backfill features.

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
        

    .. py:method:: batch_create_materialized_features(requests: List[CreateMaterializedFeatureRequest]) -> BatchCreateMaterializedFeaturesResponse

        Batch create materialized features.

        :param requests: List[:class:`CreateMaterializedFeatureRequest`]
          The requests to create materialized features.

        :returns: :class:`BatchCreateMaterializedFeaturesResponse`
        

    .. py:method:: cancel_operation(name: str)

        Cancel an operation.

        :param name: str
          The name of the operation resource to be cancelled.


        

    .. py:method:: create_feature(feature: Feature) -> Feature

        Create a Feature.

        :param feature: :class:`Feature`
          Feature to create.

        :returns: :class:`Feature`
        

    .. py:method:: create_feature_spec(feature_spec: FeatureSpec) -> FeatureSpec

        Create a feature spec.

        :param feature_spec: :class:`FeatureSpec`
          The feature spec to create.

        :returns: :class:`FeatureSpec`
        

    .. py:method:: create_kafka_config(kafka_config: KafkaConfig) -> KafkaConfig

        Create a Kafka config. During PrPr, Kafka configs can be read and used when creating features under
        the entire metastore. Only the creator of the Kafka config can delete it.

        :param kafka_config: :class:`KafkaConfig`

        :returns: :class:`KafkaConfig`
        

    .. py:method:: create_materialization_set(materialization_set: MaterializationSet [, request_id: Optional[str]]) -> CreateMaterializationSetOperation

        Create a materialization set.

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
        

    .. py:method:: create_materialized_feature(materialized_feature: MaterializedFeature) -> MaterializedFeature

        Create a materialized feature.

        :param materialized_feature: :class:`MaterializedFeature`
          The materialized feature to create.

        :returns: :class:`MaterializedFeature`
        

    .. py:method:: create_stream(stream: Stream) -> Stream

        Create a Stream, a governed UC entity representing an external streaming data source.

        :param stream: :class:`Stream`
          The Stream to create.

        :returns: :class:`Stream`
        

    .. py:method:: delete_feature(full_name: str)

        Delete a Feature.

        :param full_name: str
          Name of the feature to delete.


        

    .. py:method:: delete_feature_spec(name: str)

        Delete a feature spec.

        :param name: str
          Three-part name (catalog.schema.feature_spec) of the feature spec to delete.


        

    .. py:method:: delete_kafka_config(name: str)

        Delete a Kafka config. During PrPr, Kafka configs can be read and used when creating features under
        the entire metastore. Only the creator of the Kafka config can delete it.

        :param name: str
          Name of the Kafka config to delete.


        

    .. py:method:: delete_materialization_set(materialization_set_id: str [, allow_missing: Optional[bool], request_id: Optional[str]]) -> DeleteMaterializationSetOperation

        Delete a materialization set and every materialized feature in it. The set is gone afterwards, so a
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
        

    .. py:method:: delete_materialized_feature(materialized_feature_id: str)

        Delete a materialized feature.

        :param materialized_feature_id: str
          The ID of the materialized feature to delete.


        

    .. py:method:: delete_stream(name: str)

        Delete a Stream by its full three-part name (catalog.schema.stream).

        :param name: str
          Full three-part name (catalog.schema.stream) of the Stream to delete.


        

    .. py:method:: get_feature(full_name: str) -> Feature

        Get a Feature.

        :param full_name: str
          Name of the feature to get.

        :returns: :class:`Feature`
        

    .. py:method:: get_feature_spec(name: str) -> FeatureSpec

        Get a feature spec.

        :param name: str
          Three-part name (catalog.schema.feature_spec) of the feature spec to get.

        :returns: :class:`FeatureSpec`
        

    .. py:method:: get_kafka_config(name: str) -> KafkaConfig

        Get a Kafka config. During PrPr, Kafka configs can be read and used when creating features under the
        entire metastore. Only the creator of the Kafka config can delete it.

        :param name: str
          Name of the Kafka config to get.

        :returns: :class:`KafkaConfig`
        

    .. py:method:: get_materialization_set(materialization_set_id: str [, view: Optional[MaterializationView]]) -> MaterializationSet

        Get a materialization set and the materialized features in it. A set whose materialized feature
        members have all been deleted is returned with an empty member list.

        :param materialization_set_id: str
          The ID of the materialization set.
        :param view: :class:`MaterializationView` (optional)
          Which readiness details to return.

        :returns: :class:`MaterializationSet`
        

    .. py:method:: get_materialized_feature(materialized_feature_id: str [, view: Optional[MaterializationView]]) -> MaterializedFeature

        Get a materialized feature.

        :param materialized_feature_id: str
          The ID of the materialized feature.
        :param view: :class:`MaterializationView` (optional)
          Which readiness details to return.

        :returns: :class:`MaterializedFeature`
        

    .. py:method:: get_operation(name: str) -> Operation

        Get an operation.

        :param name: str
          The name of the operation resource.

        :returns: :class:`Operation`
        

    .. py:method:: get_stream(name: str) -> Stream

        Get a Stream by its full three-part name (catalog.schema.stream).

        :param name: str
          Full three-part name (catalog.schema.stream) of the Stream to get.

        :returns: :class:`Stream`
        

    .. py:method:: list_features(catalog_name: str, schema_name: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Feature]

        List Features.

        :param catalog_name: str
          Name of parent catalog for features of interest.
        :param schema_name: str
          Name of parent schema relative to its parent catalog.
        :param page_size: int (optional)
          The maximum number of results to return.
        :param page_token: str (optional)
          Pagination token to go to the next page based on a previous query.

        :returns: Iterator over :class:`Feature`
        

    .. py:method:: list_kafka_configs( [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[KafkaConfig]

        List Kafka configs. During PrPr, Kafka configs can be read and used when creating features under the
        entire metastore. Only the creator of the Kafka config can delete it.

        :param page_size: int (optional)
          The maximum number of results to return.
        :param page_token: str (optional)
          Pagination token to go to the next page based on a previous query.

        :returns: Iterator over :class:`KafkaConfig`
        

    .. py:method:: list_materialized_features( [, feature_name: Optional[str], page_size: Optional[int], page_token: Optional[str]]) -> Iterator[MaterializedFeature]

        List materialized features.

        :param feature_name: str (optional)
          Filter by feature name. If specified, only materialized features materialized from this feature will
          be returned.
        :param page_size: int (optional)
          The maximum number of results to return. Defaults to 100 if not specified. Cannot be greater than
          1000.
        :param page_token: str (optional)
          Pagination token to go to the next page based on a previous query.

        :returns: Iterator over :class:`MaterializedFeature`
        

    .. py:method:: list_streams( [, page_size: Optional[int], page_token: Optional[str], parent: Optional[str]]) -> Iterator[Stream]

        List Streams under a given catalog.schema parent.

        :param page_size: int (optional)
          The maximum number of results to return.
        :param page_token: str (optional)
          Pagination token to go to the next page based on a previous query.
        :param parent: str (optional)
          Two-part name (catalog.schema) of the parent under which to list Streams.

        :returns: Iterator over :class:`Stream`
        

    .. py:method:: purge_feature_entities(features: List[str], entities_table: str [, budget_policy_id: Optional[str], delete_rows: Optional[bool], request_id: Optional[str], tags: Optional[Dict[str, str]]]) -> PurgeFeatureEntitiesOperation

        Purge materialized feature values for specified entities.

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
        

    .. py:method:: trigger_materialization_set(materialization_set_id: str [, materialization_time: Optional[Timestamp], request_id: Optional[str]]) -> TriggerMaterializationSetOperation

        Requests materialization of all members of the set. The set must be nonempty and contain only batch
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
        

    .. py:method:: update_feature(full_name: str, feature: Feature, update_mask: str) -> Feature

        Update a Feature.

        :param full_name: str
          The full three-part name (catalog, schema, name) of the feature.
        :param feature: :class:`Feature`
          Feature whose full_name identifies the target. Only description is mutable.
        :param update_mask: str
          Fields to update. The only supported path is description.

        :returns: :class:`Feature`
        

    .. py:method:: update_kafka_config(name: str, kafka_config: KafkaConfig, update_mask: FieldMask) -> KafkaConfig

        Update a Kafka config. During PrPr, Kafka configs can be read and used when creating features under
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
        

    .. py:method:: update_materialization_set(materialization_set_id: str, materialization_set: MaterializationSet, update_mask: FieldMask [, request_id: Optional[str]]) -> UpdateMaterializationSetOperation

        Updates a materialization set. Supports changing pause settings and deleting materialized features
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
        

    .. py:method:: update_materialized_feature(materialized_feature_id: str, materialized_feature: MaterializedFeature, update_mask: str) -> MaterializedFeature

        Updates a materialized feature.

        :param materialized_feature_id: str
          Server-assigned unique identifier for the materialized feature.
        :param materialized_feature: :class:`MaterializedFeature`
          The materialized feature to update.
        :param update_mask: str
          The fields to update. Only ``pipeline_schedule_state`` is supported.

        :returns: :class:`MaterializedFeature`
        

    .. py:method:: update_stream(name: str, stream: Stream, update_mask: FieldMask) -> Stream

        Update a Stream. Only fields listed in ``update_mask`` are mutated.

        :param name: str
          Full three-part (catalog.schema.stream) name of the stream.
        :param stream: :class:`Stream`
          The Stream to update.
        :param update_mask: FieldMask
          The list of fields to update.

        :returns: :class:`Stream`
        