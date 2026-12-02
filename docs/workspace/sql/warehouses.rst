``w.warehouses``: SQL Warehouses
================================
.. currentmodule:: databricks.sdk.service.sql

.. py:class:: WarehousesAPI

    A SQL warehouse is a compute resource that lets you run SQL commands on data objects within Databricks
    SQL. Compute resources are infrastructure resources that provide processing capabilities in the cloud.

    .. py:method:: create( [, auto_stop_mins: Optional[int], channel: Optional[Channel], cluster_size: Optional[str], creator_name: Optional[str], customer_version_label: Optional[str], enable_photon: Optional[bool], enable_serverless_compute: Optional[bool], instance_profile_arn: Optional[str], max_dbu: Optional[int], max_num_clusters: Optional[int], min_num_clusters: Optional[int], name: Optional[str], reyden_cluster_size_multiplier: Optional[float], spot_instance_policy: Optional[SpotInstancePolicy], statement_timeout: Optional[int], tags: Optional[EndpointTags], warehouse_type: Optional[CreateWarehouseRequestWarehouseType]]) -> Wait[GetWarehouseResponse]


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            from databricks.sdk.service import sql
            
            w = WorkspaceClient()
            
            created = w.warehouses.create(
                name=f"sdk-{time.time_ns()}",
                cluster_size="2X-Small",
                max_num_clusters=1,
                auto_stop_mins=10,
                tags=sql.EndpointTags(
                    custom_tags=[sql.EndpointTagPair(key="Owner", value="eng-dev-ecosystem-team_at_databricks.com")]
                ),
            ).result()
            
            # cleanup
            w.warehouses.delete(id=created.id)

        Creates a new SQL warehouse.

        :param auto_stop_mins: int (optional)
          The amount of time in minutes that a SQL warehouse must be idle (i.e., no RUNNING queries) before it
          is automatically stopped.

          Supported values:

          - Must be == 0 or >= 1 min for serverless warehouses.
          - Must be == 0 or >= 10 mins for classic and pro warehouses.
          - 0 indicates no autostop.

          Defaults to 120 mins
        :param channel: :class:`Channel` (optional)
          Channel that determines which Databricks SQL version the warehouse runs.
        :param cluster_size: str (optional)
          Size of the clusters allocated for this warehouse. Increasing the size of a spark cluster allows you
          to run larger queries on it. If you want to increase the number of concurrent queries, please tune
          max_num_clusters.

          Supported values:

          - 2X-Small
          - X-Small
          - Small
          - Medium
          - Large
          - X-Large
          - 2X-Large
          - 3X-Large
          - 4X-Large
          - 5X-Large
        :param creator_name: str (optional)
          Name of the user who created the warehouse. Set by the server and ignored in requests.
        :param customer_version_label: str (optional)
          Compute version label for a Real-Time warehouse. This field is output only.
        :param enable_photon: bool (optional)
          Configures whether the warehouse should use Photon optimized clusters.

          Defaults to true.
        :param enable_serverless_compute: bool (optional)
          Configures whether the warehouse should use serverless compute
        :param instance_profile_arn: str (optional)
          Deprecated. Instance profile used to pass IAM role to the cluster
        :param max_dbu: int (optional)
          Maximum autoscaling capacity of a Real-Time SQL warehouse, in DBU per hour. Must be at least the
          minimum DBU for the selected warehouse size and no greater than the configured DBU limit. Actual
          capacity may be below this ceiling.
        :param max_num_clusters: int (optional)
          Maximum number of clusters that the autoscaler will create to handle concurrent queries.

          Supported values:

          - Must be >= min_num_clusters
          - Must be <= 40.

          Defaults to min_clusters if unset.
        :param min_num_clusters: int (optional)
          Minimum number of available clusters that will be maintained for this SQL warehouse. Increasing this
          will ensure that a larger number of clusters are always running and therefore may reduce the cold
          start time for new queries. This is similar to reserved vs. revocable cores in a resource manager.

          Supported values:

          - Must be > 0
          - Must be <= min(max_num_clusters, 30)

          Defaults to 1
        :param name: str (optional)
          Logical name for the warehouse.

          Supported values:

          - Must be unique within an org.
          - Must be 1 to 100 characters.
        :param reyden_cluster_size_multiplier: float (optional)
          Cluster size multiplier for Reyden warehouses. Scales the effective compute capacity relative to the
          nominal virtual cluster size. Only meaningful when the warehouse is of Reyden type.

          Accepted range: 1.0 to the workspace-configured maximum (decimals allowed). The default maximum is
          100.0.

          - Values below 1.0 are normalized to 1.0.
          - Values above the configured maximum are capped at that maximum.
          - When absent, the warehouse is treated as having a multiplier of 1.0.
        :param spot_instance_policy: :class:`SpotInstancePolicy` (optional)
          Configures whether the warehouse should use spot instances. COST_OPTIMIZED uses spot instances where
          the cloud provider supports them, and RELIABILITY_OPTIMIZED uses on-demand instances only.
        :param statement_timeout: int (optional)
          Maximum time in seconds that a statement can run on this warehouse before it is cancelled. Set to 0
          to remove the warehouse-level timeout. Changing the value of a running warehouse restarts it. See
          https://docs.databricks.com/aws/en/sql/language-manual/parameters/statement_timeout.
        :param tags: :class:`EndpointTags` (optional)
          A set of key-value pairs that will be tagged on all resources (e.g., AWS instances and EBS volumes)
          associated with this SQL warehouse.

          Supported values:

          - Number of tags < 45.
        :param warehouse_type: :class:`CreateWarehouseRequestWarehouseType` (optional)
          Warehouse type: ``PRO``, ``CLASSIC``, or ``REALTIME``. For serverless compute, use ``PRO`` or
          ``REALTIME`` with ``enable_serverless_compute=true``. ``REALTIME`` requires serverless compute and
          Photon; ``enable_photon`` defaults to ``true``.

        :returns:
          Long-running operation waiter for :class:`GetWarehouseResponse`.
          See :method:wait_get_warehouse_running for more details.
        

    .. py:method:: create_and_wait( [, auto_stop_mins: Optional[int], channel: Optional[Channel], cluster_size: Optional[str], creator_name: Optional[str], customer_version_label: Optional[str], enable_photon: Optional[bool], enable_serverless_compute: Optional[bool], instance_profile_arn: Optional[str], max_dbu: Optional[int], max_num_clusters: Optional[int], min_num_clusters: Optional[int], name: Optional[str], reyden_cluster_size_multiplier: Optional[float], spot_instance_policy: Optional[SpotInstancePolicy], statement_timeout: Optional[int], tags: Optional[EndpointTags], warehouse_type: Optional[CreateWarehouseRequestWarehouseType], timeout: datetime.timedelta = 0:20:00]) -> GetWarehouseResponse


    .. py:method:: create_default_warehouse_override(default_warehouse_override: DefaultWarehouseOverride, default_warehouse_override_id: str) -> DefaultWarehouseOverride

        Creates a new default warehouse override for a user. Users can create their own override. Admins can
        create overrides for any user. If the user already has an override, the request fails with
        ``ALREADY_EXISTS``.

        :param default_warehouse_override: :class:`DefaultWarehouseOverride`
          Required. The default warehouse override to create.
        :param default_warehouse_override_id: str
          Required. The ID to use for the override, which will become the final component of the override's
          resource name. Can be a numeric user ID or the literal string "me" for the current user.

        :returns: :class:`DefaultWarehouseOverride`
        

    .. py:method:: delete(id: str)

        Deletes a SQL warehouse.

        :param id: str
          Required. Id of the SQL warehouse.


        

    .. py:method:: delete_default_warehouse_override(name: str)

        Deletes the default warehouse override for a user. Users can delete their own override. Admins can
        delete overrides for any user. After deletion, the workspace default warehouse will be used.

        :param name: str
          Required. The resource name of the default warehouse override to delete. Format:
          default-warehouse-overrides/{default_warehouse_override_id} The default_warehouse_override_id can be
          a numeric user ID or the literal string "me" for the current user.


        

    .. py:method:: edit(id: str [, auto_stop_mins: Optional[int], channel: Optional[Channel], cluster_size: Optional[str], creator_name: Optional[str], customer_version_label: Optional[str], enable_photon: Optional[bool], enable_serverless_compute: Optional[bool], instance_profile_arn: Optional[str], max_dbu: Optional[int], max_num_clusters: Optional[int], min_num_clusters: Optional[int], name: Optional[str], reyden_cluster_size_multiplier: Optional[float], spot_instance_policy: Optional[SpotInstancePolicy], statement_timeout: Optional[int], tags: Optional[EndpointTags], warehouse_type: Optional[EditWarehouseRequestWarehouseType]]) -> Wait[GetWarehouseResponse]


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            from databricks.sdk.service import sql
            
            w = WorkspaceClient()
            
            created = w.warehouses.create(
                name=f"sdk-{time.time_ns()}",
                cluster_size="2X-Small",
                max_num_clusters=1,
                auto_stop_mins=10,
                tags=sql.EndpointTags(
                    custom_tags=[sql.EndpointTagPair(key="Owner", value="eng-dev-ecosystem-team_at_databricks.com")]
                ),
            ).result()
            
            _ = w.warehouses.edit(
                id=created.id,
                name=f"sdk-{time.time_ns()}",
                cluster_size="2X-Small",
                max_num_clusters=1,
                auto_stop_mins=10,
            )
            
            # cleanup
            w.warehouses.delete(id=created.id)

        Updates the configuration for a SQL warehouse.

        :param id: str
          Required. Id of the warehouse to configure.
        :param auto_stop_mins: int (optional)
          The amount of time in minutes that a SQL warehouse must be idle (i.e., no RUNNING queries) before it
          is automatically stopped.

          Supported values:

          - Must be == 0 or >= 1 min for serverless warehouses.
          - Must be == 0 or >= 10 mins for classic and pro warehouses.
          - 0 indicates no autostop.

          Defaults to 120 mins
        :param channel: :class:`Channel` (optional)
          Channel that determines which Databricks SQL version the warehouse runs.
        :param cluster_size: str (optional)
          Size of the clusters allocated for this warehouse. Increasing the size of a spark cluster allows you
          to run larger queries on it. If you want to increase the number of concurrent queries, please tune
          max_num_clusters.

          Supported values:

          - 2X-Small
          - X-Small
          - Small
          - Medium
          - Large
          - X-Large
          - 2X-Large
          - 3X-Large
          - 4X-Large
          - 5X-Large
        :param creator_name: str (optional)
          Name of the user who created the warehouse. Set by the server and ignored in requests.
        :param customer_version_label: str (optional)
          Compute version label for a Real-Time warehouse. This field is output only.
        :param enable_photon: bool (optional)
          Configures whether the warehouse should use Photon optimized clusters.

          Defaults to true.
        :param enable_serverless_compute: bool (optional)
          Configures whether the warehouse should use serverless compute
        :param instance_profile_arn: str (optional)
          Deprecated. Instance profile used to pass IAM role to the cluster
        :param max_dbu: int (optional)
          Maximum autoscaling capacity of a Real-Time SQL warehouse, in DBU per hour. Must be at least the
          minimum DBU for the selected warehouse size and no greater than the configured DBU limit. Actual
          capacity may be below this ceiling.
        :param max_num_clusters: int (optional)
          Maximum number of clusters that the autoscaler will create to handle concurrent queries.

          Supported values:

          - Must be >= min_num_clusters
          - Must be <= 40.

          Defaults to min_clusters if unset.
        :param min_num_clusters: int (optional)
          Minimum number of available clusters that will be maintained for this SQL warehouse. Increasing this
          will ensure that a larger number of clusters are always running and therefore may reduce the cold
          start time for new queries. This is similar to reserved vs. revocable cores in a resource manager.

          Supported values:

          - Must be > 0
          - Must be <= min(max_num_clusters, 30)

          Defaults to 1
        :param name: str (optional)
          Logical name for the warehouse.

          Supported values:

          - Must be unique within an org.
          - Must be 1 to 100 characters.
        :param reyden_cluster_size_multiplier: float (optional)
          Cluster size multiplier for Reyden warehouses. Scales the effective compute capacity relative to the
          nominal virtual cluster size. Only meaningful when the warehouse is of Reyden type.

          Accepted range: 1.0 to the workspace-configured maximum (decimals allowed). The default maximum is
          100.0.

          - Values below 1.0 are normalized to 1.0.
          - Values above the configured maximum are capped at that maximum.
          - When absent, the warehouse is treated as having a multiplier of 1.0.
        :param spot_instance_policy: :class:`SpotInstancePolicy` (optional)
          Configures whether the warehouse should use spot instances. COST_OPTIMIZED uses spot instances where
          the cloud provider supports them, and RELIABILITY_OPTIMIZED uses on-demand instances only.
        :param statement_timeout: int (optional)
          Maximum time in seconds that a statement can run on this warehouse before it is cancelled. Set to 0
          to remove the warehouse-level timeout. Changing the value of a running warehouse restarts it. See
          https://docs.databricks.com/aws/en/sql/language-manual/parameters/statement_timeout.
        :param tags: :class:`EndpointTags` (optional)
          A set of key-value pairs that will be tagged on all resources (e.g., AWS instances and EBS volumes)
          associated with this SQL warehouse.

          Supported values:

          - Number of tags < 45.
        :param warehouse_type: :class:`EditWarehouseRequestWarehouseType` (optional)
          Warehouse type: ``PRO``, ``CLASSIC``, or ``REALTIME``. For serverless compute, use ``PRO`` or
          ``REALTIME`` with ``enable_serverless_compute=true``. ``REALTIME`` requires serverless compute and
          Photon; ``enable_photon`` defaults to ``true``.

        :returns:
          Long-running operation waiter for :class:`GetWarehouseResponse`.
          See :method:wait_get_warehouse_running for more details.
        

    .. py:method:: edit_and_wait(id: str [, auto_stop_mins: Optional[int], channel: Optional[Channel], cluster_size: Optional[str], creator_name: Optional[str], customer_version_label: Optional[str], enable_photon: Optional[bool], enable_serverless_compute: Optional[bool], instance_profile_arn: Optional[str], max_dbu: Optional[int], max_num_clusters: Optional[int], min_num_clusters: Optional[int], name: Optional[str], reyden_cluster_size_multiplier: Optional[float], spot_instance_policy: Optional[SpotInstancePolicy], statement_timeout: Optional[int], tags: Optional[EndpointTags], warehouse_type: Optional[EditWarehouseRequestWarehouseType], timeout: datetime.timedelta = 0:20:00]) -> GetWarehouseResponse


    .. py:method:: get(id: str) -> GetWarehouseResponse


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            from databricks.sdk.service import sql
            
            w = WorkspaceClient()
            
            created = w.warehouses.create(
                name=f"sdk-{time.time_ns()}",
                cluster_size="2X-Small",
                max_num_clusters=1,
                auto_stop_mins=10,
                tags=sql.EndpointTags(
                    custom_tags=[sql.EndpointTagPair(key="Owner", value="eng-dev-ecosystem-team_at_databricks.com")]
                ),
            ).result()
            
            wh = w.warehouses.get(id=created.id)
            
            # cleanup
            w.warehouses.delete(id=created.id)

        Gets the information for a single SQL warehouse.

        :param id: str
          Required. Id of the SQL warehouse.

        :returns: :class:`GetWarehouseResponse`
        

    .. py:method:: get_default_warehouse_override(name: str) -> DefaultWarehouseOverride

        Returns the default warehouse override for a user. Users can fetch their own override. Admins can
        fetch overrides for any user. If the user has no override, the request fails with ``NOT_FOUND`` and
        the workspace default warehouse is used.

        :param name: str
          Required. The resource name of the default warehouse override to retrieve. Format:
          default-warehouse-overrides/{default_warehouse_override_id} The default_warehouse_override_id can be
          a numeric user ID or the literal string "me" for the current user.

        :returns: :class:`DefaultWarehouseOverride`
        

    .. py:method:: get_permission_levels(warehouse_id: str) -> GetWarehousePermissionLevelsResponse

        Gets the permission levels that a user can have on an object.

        :param warehouse_id: str
          The SQL warehouse for which to get or manage permissions.

        :returns: :class:`GetWarehousePermissionLevelsResponse`
        

    .. py:method:: get_permissions(warehouse_id: str) -> WarehousePermissions

        Gets the permissions of a SQL warehouse. SQL warehouses can inherit permissions from their root
        object.

        :param warehouse_id: str
          The SQL warehouse for which to get or manage permissions.

        :returns: :class:`WarehousePermissions`
        

    .. py:method:: get_workspace_warehouse_config() -> GetWorkspaceWarehouseConfigResponse

        Gets the workspace level configuration that is shared by all SQL warehouses in a workspace.


        :returns: :class:`GetWorkspaceWarehouseConfigResponse`
        

    .. py:method:: list( [, page_size: Optional[int], page_token: Optional[str], run_as_user_id: Optional[int]]) -> Iterator[EndpointInfo]


        Usage:

        .. code-block::

            from databricks.sdk import WorkspaceClient
            from databricks.sdk.service import sql
            
            w = WorkspaceClient()
            
            all = w.warehouses.list(sql.ListWarehousesRequest())

        Lists all SQL warehouses that a user has access to.

        :param page_size: int (optional)
          The max number of warehouses to return.
        :param page_token: str (optional)
          A page token, received from a previous ``ListWarehouses`` call. Provide this to retrieve the
          subsequent page; otherwise the first will be retrieved.

          When paginating, all other parameters provided to ``ListWarehouses`` must match the call that
          provided the page token.
        :param run_as_user_id: int (optional)
          Deprecated: this field is ignored by the server. Service Principal which will be used to fetch the
          list of endpoints. If not specified, SQL Gateway will use the user from the session header.

        :returns: Iterator over :class:`EndpointInfo`
        

    .. py:method:: list_default_warehouse_overrides( [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[DefaultWarehouseOverride]

        Lists all default warehouse overrides in the workspace. Only workspace administrators can list all
        overrides.

        :param page_size: int (optional)
          The maximum number of overrides to return. The service may return fewer than this value. If
          unspecified, at most 100 overrides will be returned. The maximum value is 1000; values above 1000
          will be coerced to 1000.
        :param page_token: str (optional)
          A page token, received from a previous ``ListDefaultWarehouseOverrides`` call. Provide this to
          retrieve the subsequent page.

          When paginating, all other parameters provided to ``ListDefaultWarehouseOverrides`` must match the
          call that provided the page token.

        :returns: Iterator over :class:`DefaultWarehouseOverride`
        

    .. py:method:: set_permissions(warehouse_id: str [, access_control_list: Optional[List[WarehouseAccessControlRequest]]]) -> WarehousePermissions

        Sets permissions on an object, replacing existing permissions if they exist. Deletes all direct
        permissions if none are specified. Objects can inherit permissions from their root object.

        :param warehouse_id: str
          The SQL warehouse for which to get or manage permissions.
        :param access_control_list: List[:class:`WarehouseAccessControlRequest`] (optional)

        :returns: :class:`WarehousePermissions`
        

    .. py:method:: set_workspace_warehouse_config( [, channel: Optional[Channel], config_param: Optional[RepeatedEndpointConfPairs], data_access_config: Optional[List[EndpointConfPair]], enable_serverless_compute: Optional[bool], enabled_warehouse_types: Optional[List[WarehouseTypePair]], global_param: Optional[RepeatedEndpointConfPairs], google_service_account: Optional[str], instance_profile_arn: Optional[str], security_policy: Optional[SetWorkspaceWarehouseConfigRequestSecurityPolicy], sql_configuration_parameters: Optional[RepeatedEndpointConfPairs]])

        Sets the workspace level configuration that is shared by all SQL warehouses in a workspace.

        :param channel: :class:`Channel` (optional)
          Optional: Channel selection details
        :param config_param: :class:`RepeatedEndpointConfPairs` (optional)
          Deprecated: Use sql_configuration_parameters
        :param data_access_config: List[:class:`EndpointConfPair`] (optional)
          Spark configuration applied to every warehouse in the workspace, for example to connect to an
          external Hive metastore or to configure access to cloud storage. Only allowlisted keys are accepted,
          and the JSON-serialized size must be at most 512 KB. See
          https://docs.databricks.com/aws/en/admin/sql/data-access-configuration.
        :param enable_serverless_compute: bool (optional)
          Deprecated: only setting this to true is allowed.
        :param enabled_warehouse_types: List[:class:`WarehouseTypePair`] (optional)
          List of Warehouse Types allowed in this workspace (limits allowed value of the type field in
          CreateWarehouse and EditWarehouse). Note: Some types cannot be disabled, they don't need to be
          specified in SetWorkspaceWarehouseConfig. Note: Disabling a type may cause existing warehouses to be
          converted to another type.
        :param global_param: :class:`RepeatedEndpointConfPairs` (optional)
          Deprecated: Use sql_configuration_parameters
        :param google_service_account: str (optional)
          GCP only: Google service account that the warehouse clusters use to access Google Cloud Storage.
        :param instance_profile_arn: str (optional)
          AWS Only: The instance profile used to pass an IAM role to the SQL warehouses. This configuration is
          also applied to the workspace's serverless compute for notebooks and jobs.
        :param security_policy: :class:`SetWorkspaceWarehouseConfigRequestSecurityPolicy` (optional)
          Security policy for warehouses
        :param sql_configuration_parameters: :class:`RepeatedEndpointConfPairs` (optional)
          SQL configuration parameters applied to every warehouse in the workspace. Only parameters that can
          be set at the workspace scope are accepted. See
          https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-parameters.


        

    .. py:method:: start(id: str) -> Wait[GetWarehouseResponse]

        Starts a SQL warehouse.

        :param id: str
          Required. Id of the SQL warehouse.

        :returns:
          Long-running operation waiter for :class:`GetWarehouseResponse`.
          See :method:wait_get_warehouse_running for more details.
        

    .. py:method:: start_and_wait(id: str, timeout: datetime.timedelta = 0:20:00) -> GetWarehouseResponse


    .. py:method:: stop(id: str) -> Wait[GetWarehouseResponse]

        Stops a SQL warehouse.

        :param id: str
          Required. Id of the SQL warehouse.

        :returns:
          Long-running operation waiter for :class:`GetWarehouseResponse`.
          See :method:wait_get_warehouse_stopped for more details.
        

    .. py:method:: stop_and_wait(id: str, timeout: datetime.timedelta = 0:20:00) -> GetWarehouseResponse


    .. py:method:: update_default_warehouse_override(name: str, default_warehouse_override: DefaultWarehouseOverride, update_mask: FieldMask [, allow_missing: Optional[bool]]) -> DefaultWarehouseOverride

        Updates an existing default warehouse override for a user. Users can update their own override. Admins
        can update overrides for any user. If the user has no override, the request fails with ``NOT_FOUND``
        unless ``allow_missing`` is true.

        :param name: str
          The resource name of the default warehouse override. Format:
          default-warehouse-overrides/{default_warehouse_override_id} Responses always contain the numeric
          user ID, even when the request used ``me``.
        :param default_warehouse_override: :class:`DefaultWarehouseOverride`
          Required. The default warehouse override to update. The name field must be set in the format:
          default-warehouse-overrides/{default_warehouse_override_id} The default_warehouse_override_id can be
          a numeric user ID or the literal string "me" for the current user.
        :param update_mask: FieldMask
          Required. Field mask specifying which fields to update. Only the fields specified in the mask will
          be updated. Use "*" to update all fields. When allow_missing is true, this field is ignored and all
          fields are applied.
        :param allow_missing: bool (optional)
          If set to true, and the override is not found, a new override will be created. Whenever
          ``allow_missing`` is true, ``update_mask`` is ignored and all fields are applied, whether or not the
          override already exists. Defaults to false.

        :returns: :class:`DefaultWarehouseOverride`
        

    .. py:method:: update_permissions(warehouse_id: str [, access_control_list: Optional[List[WarehouseAccessControlRequest]]]) -> WarehousePermissions

        Updates the permissions on a SQL warehouse. SQL warehouses can inherit permissions from their root
        object.

        :param warehouse_id: str
          The SQL warehouse for which to get or manage permissions.
        :param access_control_list: List[:class:`WarehouseAccessControlRequest`] (optional)

        :returns: :class:`WarehousePermissions`
        

    .. py:method:: wait_get_warehouse_running(id: str, timeout: datetime.timedelta = 0:20:00, callback: Optional[Callable[[GetWarehouseResponse], None]]) -> GetWarehouseResponse


    .. py:method:: wait_get_warehouse_stopped(id: str, timeout: datetime.timedelta = 0:20:00, callback: Optional[Callable[[GetWarehouseResponse], None]]) -> GetWarehouseResponse
