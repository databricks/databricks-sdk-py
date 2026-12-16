``w.pipelines``: Pipelines
==========================
.. currentmodule:: databricks.sdk.service.pipelines

.. py:class:: PipelinesAPI

    The Lakeflow Spark Declarative Pipelines API allows you to create, edit, delete, start, and view details
    about pipelines.

    Spark Declarative Pipelines is a framework for building reliable, maintainable, and testable data
    processing pipelines. You define the transformations to perform on your data, and Spark Declarative
    Pipelines manages task orchestration, cluster management, monitoring, data quality, and error handling.

    Instead of defining your data pipelines using a series of separate Apache Spark tasks, Spark Declarative
    Pipelines manages how your data is transformed based on a target schema you define for each processing
    step. You can also enforce data quality with Spark Declarative Pipelines expectations. Expectations allow
    you to define expected data quality and specify how to handle records that fail those expectations.

    .. py:method:: apply_environment(pipeline_id: str) -> ApplyEnvironmentRequestResponse

        Applies the current pipeline environment onto the pipeline compute. The environment applied can be
        used by subsequent dev-mode updates.

        :param pipeline_id: str
          The ID of the pipeline to apply the environment to.

        :returns: :class:`ApplyEnvironmentRequestResponse`
        

    .. py:method:: clone(pipeline_id: str [, allow_duplicate_names: Optional[bool], budget_policy_id: Optional[str], catalog: Optional[str], channel: Optional[str], clone_mode: Optional[CloneMode], clusters: Optional[List[PipelineCluster]], configuration: Optional[Dict[str, str]], continuous: Optional[bool], deployment: Optional[PipelineDeployment], development: Optional[bool], edition: Optional[str], environment: Optional[PipelinesEnvironment], event_log: Optional[EventLogSpec], expected_last_modified: Optional[int], filters: Optional[Filters], gateway_definition: Optional[IngestionGatewayPipelineDefinition], id: Optional[str], ingestion_definition: Optional[IngestionPipelineDefinition], libraries: Optional[List[PipelineLibrary]], name: Optional[str], notifications: Optional[List[Notifications]], parent_path: Optional[str], photon: Optional[bool], restart_window: Optional[RestartWindow], root_path: Optional[str], schema: Optional[str], serverless: Optional[bool], serverless_compute_id: Optional[str], storage: Optional[str], tags: Optional[Dict[str, str]], target: Optional[str], testing: Optional[PipelineTesting], trigger: Optional[PipelineTrigger], usage_policy_id: Optional[str]]) -> ClonePipelineResponse

        Creates a new pipeline using Unity Catalog from a pipeline using Hive Metastore. This method returns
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
        

    .. py:method:: create( [, allow_duplicate_names: Optional[bool], budget_policy_id: Optional[str], catalog: Optional[str], channel: Optional[str], clusters: Optional[List[PipelineCluster]], configuration: Optional[Dict[str, str]], continuous: Optional[bool], deployment: Optional[PipelineDeployment], development: Optional[bool], dry_run: Optional[bool], edition: Optional[str], environment: Optional[PipelinesEnvironment], event_log: Optional[EventLogSpec], filters: Optional[Filters], gateway_definition: Optional[IngestionGatewayPipelineDefinition], id: Optional[str], ingestion_definition: Optional[IngestionPipelineDefinition], libraries: Optional[List[PipelineLibrary]], name: Optional[str], notifications: Optional[List[Notifications]], parameters: Optional[Dict[str, str]], parent_path: Optional[str], photon: Optional[bool], restart_window: Optional[RestartWindow], root_path: Optional[str], run_as: Optional[RunAs], schema: Optional[str], serverless: Optional[bool], serverless_compute_id: Optional[str], storage: Optional[str], tags: Optional[Dict[str, str]], target: Optional[str], testing: Optional[PipelineTesting], trigger: Optional[PipelineTrigger], usage_policy_id: Optional[str]]) -> CreatePipelineResponse


        Usage:

        .. code-block::

            import os
            import time
            
            from databricks.sdk import WorkspaceClient
            from databricks.sdk.service import pipelines
            
            w = WorkspaceClient()
            
            notebook_path = f"/Users/{w.current_user.me().user_name}/sdk-{time.time_ns()}"
            
            created = w.pipelines.create(
                continuous=False,
                name=f"sdk-{time.time_ns()}",
                libraries=[pipelines.PipelineLibrary(notebook=pipelines.NotebookLibrary(path=notebook_path))],
                clusters=[
                    pipelines.PipelineCluster(
                        instance_pool_id=os.environ["TEST_INSTANCE_POOL_ID"],
                        label="default",
                        num_workers=1,
                        custom_tags={
                            "cluster_type": "default",
                        },
                    )
                ],
            )
            
            # cleanup
            w.pipelines.delete(pipeline_id=created.pipeline_id)

        Creates a new data processing pipeline based on the requested configuration. If successful, this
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
        

    .. py:method:: delete(pipeline_id: str [, cascade: Optional[bool], force: Optional[bool]])

        Deletes a pipeline. If the pipeline publishes to Unity Catalog, pipeline deletion will cascade to all
        pipeline tables. Please reach out to Databricks support for assistance to undo this action.

        :param pipeline_id: str
          The ID of the pipeline to delete.
        :param cascade: bool (optional)
          If false, pipeline deletion will not cascade to its datasets (MVs, STs, Views). By default, this
          parameter will be true and all tables will be deleted with the pipeline.
        :param force: bool (optional)
          If true, deletion will proceed even if resource cleanup fails. By default, deletion will fail if
          resources cleanup is required but fails.


        

    .. py:method:: get(pipeline_id: str) -> GetPipelineResponse


        Usage:

        .. code-block::

            import os
            import time
            
            from databricks.sdk import WorkspaceClient
            from databricks.sdk.service import pipelines
            
            w = WorkspaceClient()
            
            notebook_path = f"/Users/{w.current_user.me().user_name}/sdk-{time.time_ns()}"
            
            created = w.pipelines.create(
                continuous=False,
                name=f"sdk-{time.time_ns()}",
                libraries=[pipelines.PipelineLibrary(notebook=pipelines.NotebookLibrary(path=notebook_path))],
                clusters=[
                    pipelines.PipelineCluster(
                        instance_pool_id=os.environ["TEST_INSTANCE_POOL_ID"],
                        label="default",
                        num_workers=1,
                        custom_tags={
                            "cluster_type": "default",
                        },
                    )
                ],
            )
            
            by_id = w.pipelines.get(pipeline_id=created.pipeline_id)
            
            # cleanup
            w.pipelines.delete(pipeline_id=created.pipeline_id)

        Returns the details of a pipeline, including its settings, current state, and the status of its most
        recent updates.

        :param pipeline_id: str
          The ID of the pipeline.

        :returns: :class:`GetPipelineResponse`
        

    .. py:method:: get_permission_levels(pipeline_id: str) -> GetPipelinePermissionLevelsResponse

        Gets the permission levels that a user can have on an object.

        :param pipeline_id: str
          The pipeline for which to get or manage permissions.

        :returns: :class:`GetPipelinePermissionLevelsResponse`
        

    .. py:method:: get_permissions(pipeline_id: str) -> PipelinePermissions

        Gets the permissions of a pipeline. Pipelines can inherit permissions from their root object.

        :param pipeline_id: str
          The pipeline for which to get or manage permissions.

        :returns: :class:`PipelinePermissions`
        

    .. py:method:: get_update(pipeline_id: str, update_id: str) -> GetUpdateResponse

        Gets an update from an active pipeline.

        :param pipeline_id: str
          The ID of the pipeline.
        :param update_id: str
          The ID of the update.

        :returns: :class:`GetUpdateResponse`
        

    .. py:method:: list_graph_elements(pipeline_id: str, update_id: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[GraphElement]

        Lists the elements of a completed pipeline update's graph (datasets, sinks and flows) with the data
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
        

    .. py:method:: list_pipeline_events(pipeline_id: str [, filter: Optional[str], max_results: Optional[int], order_by: Optional[List[str]], page_token: Optional[str]]) -> Iterator[PipelineEvent]


        Usage:

        .. code-block::

            import os
            import time
            
            from databricks.sdk import WorkspaceClient
            from databricks.sdk.service import pipelines
            
            w = WorkspaceClient()
            
            notebook_path = f"/Users/{w.current_user.me().user_name}/sdk-{time.time_ns()}"
            
            created = w.pipelines.create(
                continuous=False,
                name=f"sdk-{time.time_ns()}",
                libraries=[pipelines.PipelineLibrary(notebook=pipelines.NotebookLibrary(path=notebook_path))],
                clusters=[
                    pipelines.PipelineCluster(
                        instance_pool_id=os.environ["TEST_INSTANCE_POOL_ID"],
                        label="default",
                        num_workers=1,
                        custom_tags={
                            "cluster_type": "default",
                        },
                    )
                ],
            )
            
            events = w.pipelines.list_pipeline_events(pipeline_id=created.pipeline_id)
            
            # cleanup
            w.pipelines.delete(pipeline_id=created.pipeline_id)

        Retrieves events for a pipeline.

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
        

    .. py:method:: list_pipelines( [, filter: Optional[str], max_results: Optional[int], order_by: Optional[List[str]], page_token: Optional[str]]) -> Iterator[PipelineStateInfo]


        Usage:

        .. code-block::

            from databricks.sdk import WorkspaceClient
            from databricks.sdk.service import pipelines
            
            w = WorkspaceClient()
            
            all = w.pipelines.list_pipelines(pipelines.ListPipelinesRequest())

        Lists pipelines defined in the Spark Declarative Pipelines system.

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
        

    .. py:method:: list_updates(pipeline_id: str [, max_results: Optional[int], page_token: Optional[str], until_update_id: Optional[str]]) -> ListUpdatesResponse

        List updates for an active pipeline.

        :param pipeline_id: str
          The pipeline to return updates for.
        :param max_results: int (optional)
          Max number of entries to return in a single page.
        :param page_token: str (optional)
          Page token returned by previous call
        :param until_update_id: str (optional)
          If present, returns updates until and including this update_id.

        :returns: :class:`ListUpdatesResponse`
        

    .. py:method:: set_permissions(pipeline_id: str [, access_control_list: Optional[List[PipelineAccessControlRequest]]]) -> PipelinePermissions

        Sets permissions on an object, replacing existing permissions if they exist. Deletes all direct
        permissions if none are specified. Objects can inherit permissions from their root object.

        :param pipeline_id: str
          The pipeline for which to get or manage permissions.
        :param access_control_list: List[:class:`PipelineAccessControlRequest`] (optional)

        :returns: :class:`PipelinePermissions`
        

    .. py:method:: start_update(pipeline_id: str [, cause: Optional[StartUpdateCause], development: Optional[bool], full_refresh: Optional[bool], full_refresh_selection: Optional[List[str]], full_refresh_selection_by_path: Optional[List[str]], parameters: Optional[Dict[str, str]], refresh_selection: Optional[List[str]], refresh_selection_by_path: Optional[List[str]], repair_requests: Optional[List[RepairRequest]], replace_where_overrides: Optional[List[ReplaceWhereOverride]], reset_checkpoint_selection: Optional[List[str]], rewind_spec: Optional[RewindSpec], test_only: Optional[bool], test_options: Optional[PipelineTestOptions], validate_only: Optional[bool]]) -> StartUpdateResponse

        Starts a new update for the pipeline. If there is already an active update for the pipeline, the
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
        

    .. py:method:: stop(pipeline_id: str) -> Wait[GetPipelineResponse]

        Stops the pipeline by canceling the active update. If there is no active update for the pipeline, this
        request is a no-op.

        :param pipeline_id: str
          The ID of the pipeline to stop.

        :returns:
          Long-running operation waiter for :class:`GetPipelineResponse`.
          See :method:wait_get_pipeline_idle for more details.
        

    .. py:method:: stop_and_wait(pipeline_id: str, timeout: datetime.timedelta = 0:20:00) -> GetPipelineResponse


    .. py:method:: update(pipeline_id: str [, allow_duplicate_names: Optional[bool], budget_policy_id: Optional[str], catalog: Optional[str], channel: Optional[str], clusters: Optional[List[PipelineCluster]], configuration: Optional[Dict[str, str]], continuous: Optional[bool], deployment: Optional[PipelineDeployment], development: Optional[bool], edition: Optional[str], environment: Optional[PipelinesEnvironment], event_log: Optional[EventLogSpec], expected_last_modified: Optional[int], filters: Optional[Filters], gateway_definition: Optional[IngestionGatewayPipelineDefinition], id: Optional[str], ingestion_definition: Optional[IngestionPipelineDefinition], libraries: Optional[List[PipelineLibrary]], name: Optional[str], notifications: Optional[List[Notifications]], parameters: Optional[Dict[str, str]], parent_path: Optional[str], photon: Optional[bool], restart_window: Optional[RestartWindow], root_path: Optional[str], run_as: Optional[RunAs], schema: Optional[str], serverless: Optional[bool], serverless_compute_id: Optional[str], storage: Optional[str], tags: Optional[Dict[str, str]], target: Optional[str], testing: Optional[PipelineTesting], trigger: Optional[PipelineTrigger], usage_policy_id: Optional[str]])


        Usage:

        .. code-block::

            import os
            import time
            
            from databricks.sdk import WorkspaceClient
            from databricks.sdk.service import pipelines
            
            w = WorkspaceClient()
            
            notebook_path = f"/Users/{w.current_user.me().user_name}/sdk-{time.time_ns()}"
            
            created = w.pipelines.create(
                continuous=False,
                name=f"sdk-{time.time_ns()}",
                libraries=[pipelines.PipelineLibrary(notebook=pipelines.NotebookLibrary(path=notebook_path))],
                clusters=[
                    pipelines.PipelineCluster(
                        instance_pool_id=os.environ["TEST_INSTANCE_POOL_ID"],
                        label="default",
                        num_workers=1,
                        custom_tags={
                            "cluster_type": "default",
                        },
                    )
                ],
            )
            
            w.pipelines.update(
                pipeline_id=created.pipeline_id,
                name=f"sdk-{time.time_ns()}",
                libraries=[pipelines.PipelineLibrary(notebook=pipelines.NotebookLibrary(path=notebook_path))],
                clusters=[
                    pipelines.PipelineCluster(
                        instance_pool_id=os.environ["TEST_INSTANCE_POOL_ID"],
                        label="default",
                        num_workers=1,
                        custom_tags={
                            "cluster_type": "default",
                        },
                    )
                ],
            )
            
            # cleanup
            w.pipelines.delete(pipeline_id=created.pipeline_id)

        Updates a pipeline with the supplied configuration.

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


        

    .. py:method:: update_permissions(pipeline_id: str [, access_control_list: Optional[List[PipelineAccessControlRequest]]]) -> PipelinePermissions

        Updates the permissions on a pipeline. Pipelines can inherit permissions from their root object.

        :param pipeline_id: str
          The pipeline for which to get or manage permissions.
        :param access_control_list: List[:class:`PipelineAccessControlRequest`] (optional)

        :returns: :class:`PipelinePermissions`
        

    .. py:method:: wait_get_pipeline_idle(pipeline_id: str, timeout: datetime.timedelta = 0:20:00, callback: Optional[Callable[[GetPipelineResponse], None]]) -> GetPipelineResponse
