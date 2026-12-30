``w.postgres``: Postgres
========================
.. currentmodule:: databricks.sdk.service.postgres

.. py:class:: PostgresAPI

    Use the Postgres API to create and manage Lakebase Autoscaling Postgres infrastructure, including
    projects, branches, compute endpoints, and roles.

    This API manages database infrastructure only. To query or modify data, use the Data API or direct SQL
    connections.

    **About resource IDs and names**

    Resources are identified by hierarchical resource names like
    ``projects/{project_id}/branches/{branch_id}/endpoints/{endpoint_id}``. The ``name`` field on each
    resource contains this full path and is output-only. Note that ``name`` refers to this resource path, not
    the user-visible ``display_name``.

    .. py:method:: acknowledge_assessment_warnings(name: str) -> AcknowledgeAssessmentWarningsOperation

        Acknowledges non-blocking warnings on a specific assessment.

        :param name: str
          Required. The assessment resource name, in the format
          ``migrations/{migration}/assessments/{assessment}``.

        :returns: :class:`Operation`
        

    .. py:method:: assess_migration(name: str) -> AssessMigrationOperation

        Creates an immutable assessment run for the migration's current source configuration.

        :param name: str
          Required. The migration resource name, in the format ``migrations/{migration}``.

        :returns: :class:`Operation`
        

    .. py:method:: create_branch(parent: str, branch: Branch, branch_id: str [, replace_existing: Optional[bool]]) -> CreateBranchOperation

        Creates a new database branch in the project.

        :param parent: str
          The Project where this Branch will be created. Format: projects/{project_id}
        :param branch: :class:`Branch`
          The Branch to create.
        :param branch_id: str
          The ID to use for the Branch. This becomes the final component of the branch's resource name. The ID
          is required and must be 1-63 characters long, start with a lowercase letter, and contain only
          lowercase letters, numbers, and hyphens. For example, ``development`` becomes
          ``projects/my-app/branches/development``.
        :param replace_existing: bool (optional)
          If true, update the branch if it already exists instead of returning an error.

        :returns: :class:`Operation`
        

    .. py:method:: create_catalog(catalog: Catalog, catalog_id: str) -> CreateCatalogOperation

        Registers a Postgres database from a Lakebase project branch as a catalog in Unity Catalog, so that
        its schemas, tables and views are governed and discoverable through Unity Catalog. The catalog is
        read-only; the data stays managed through Postgres. Returns a long-running operation. Poll it until
        done is true; its response holds the new catalog. For an overview, see
        https://docs.databricks.com/aws/en/oltp/projects/register-uc.

        :param catalog: :class:`Catalog`
        :param catalog_id: str
          The ID of the catalog to create, which is also its name in Unity Catalog. It becomes the last
          segment of the catalog's resource name, catalogs/{catalog_id}.

        :returns: :class:`Operation`
        

    .. py:method:: create_cdf_config(parent: str, cdf_config: CdfConfig [, cdf_config_id: Optional[str]]) -> CreateCdfConfigOperation

        Create a CDF configuration that materializes the change data feed for all tables in a Postgres schema
        as open-format Delta tables in Unity Catalog. Once created, each table's change history is
        continuously written to its corresponding Lakehouse table. The creating identity, or the run-as
        service principal, needs USE CATALOG on the catalog and USE SCHEMA and CREATE TABLE on the schema. The
        returned operation is already done: it means the configuration was saved, not that the initial
        snapshot has finished. Track each table's progress with its CdfStatus.

        :param parent: str
          The parent database under which to create the CdfConfig. Format:
          projects/{project}/branches/{branch}/databases/{database}
        :param cdf_config: :class:`CdfConfig`
          The CdfConfig to create. The catalog, schema, and postgres_schema fields are required;
          service_principal is optional. All other fields are output only and ignored on input.
        :param cdf_config_id: str (optional)
          The user-specified id for the CdfConfig, forming the final segment of its resource name. Must match
          the pattern ``[a-z][a-z0-9_]{0,62}``. Defaults to the Postgres schema name when omitted.

        :returns: :class:`Operation`
        

    .. py:method:: create_data_api(parent: str, data_api: DataApi) -> CreateDataApiOperation

        Enable Data API for a database.

        :param parent: str
          Parent database: projects/{project_id}/branches/{branch_id}/databases/{database_id}
        :param data_api: :class:`DataApi`
          The Data API configuration to create.

        :returns: :class:`Operation`
        

    .. py:method:: create_database(parent: str, database: Database [, database_id: Optional[str], replace_existing: Optional[bool]]) -> CreateDatabaseOperation

        Create a Database.

        Creates a database in the specified branch. A branch can have multiple databases.

        :param parent: str
          The Branch where this Database will be created. Format: projects/{project_id}/branches/{branch_id}
        :param database: :class:`Database`
          The desired specification of a Database.
        :param database_id: str (optional)
          The ID used to identify and manage the Database resource through the API. The Postgres database name
          is specified in ``spec.postgres_database``.

          This value should be 3-63 characters, start with a lowercase letter, end with a lowercase letter or
          digit, and contain only lowercase letters, digits, and hyphens.

          If database_id is not specified in the request, it is generated automatically.
        :param replace_existing: bool (optional)
          If true, update the database if it already exists instead of returning an error. This requires
          ``database_id`` to be set. Without ``database_id``, the request follows the normal create path and
          fails if the database name already exists.

        :returns: :class:`Operation`
        

    .. py:method:: create_endpoint(parent: str, endpoint: Endpoint, endpoint_id: str [, replace_existing: Optional[bool]]) -> CreateEndpointOperation

        Creates a compute endpoint in the branch. Each branch gets its read-write endpoint when the branch is
        created, so use this method to add read-only endpoints (read replicas) or, with ``replace_existing``,
        to reconfigure the existing read-write endpoint.

        :param parent: str
          The Branch where this Endpoint will be created. Format: projects/{project_id}/branches/{branch_id}
        :param endpoint: :class:`Endpoint`
          The endpoint to create. Only ``spec`` is read from this message; the system sets the other fields.
        :param endpoint_id: str
          The ID to use for the endpoint. It becomes the final segment of the endpoint's resource name,
          ``projects/{project_id}/branches/{branch_id}/endpoints/{endpoint_id}``. The ID must be 3 to 63
          characters long, start with a lowercase letter, end with a lowercase letter or digit, and contain
          only lowercase letters, digits, and hyphens.
        :param replace_existing: bool (optional)
          If true, update the endpoint if it already exists instead of returning an error. The request's
          ``spec.endpoint_type`` must match the existing endpoint's type, and the other ``spec`` fields are
          applied as an update. Use this to configure the read-write endpoint that was created together with
          the branch.

        :returns: :class:`Operation`
        

    .. py:method:: create_migration(migration: Migration, migration_id: str) -> CreateMigrationOperation

        Creates a migration.

        :param migration: :class:`Migration`
          Required. The migration to create.
        :param migration_id: str
          Required. The ID to use for the migration. It becomes the final component of the resource name
          (``migrations/{migration_id}``). It must be 1-63 characters long, start with a lowercase letter, and
          contain only lowercase letters, numbers, and hyphens.

        :returns: :class:`Operation`
        

    .. py:method:: create_project(project: Project, project_id: str) -> CreateProjectOperation

        Creates a new Lakebase Autoscaling Postgres database project, which contains branches and compute
        endpoints. The new project starts with a single branch, a read-write compute endpoint on that branch,
        a Postgres database named ``databricks_postgres``, and a Postgres role for the calling identity.

        :param project: :class:`Project`
          The Project to create.
        :param project_id: str
          The ID to use for the project. It becomes the final segment of the project's resource name,
          ``projects/{project_id}``. The ID must be 3 to 63 characters long, start with a lowercase letter,
          end with a lowercase letter or digit, and contain only lowercase letters, digits, and hyphens. The
          ID of a soft-deleted project stays reserved until that project is permanently deleted.

        :returns: :class:`Operation`
        

    .. py:method:: create_role(parent: str, role: Role [, replace_existing: Optional[bool], role_id: Optional[str]]) -> CreateRoleOperation

        Creates a new Postgres role in the branch.

        :param parent: str
          The Branch where this Role is created. Format: projects/{project_id}/branches/{branch_id}
        :param role: :class:`Role`
          The desired specification of a Role.
        :param replace_existing: bool (optional)
          If true, update the role if it already exists instead of returning an error. This requires
          ``role_id`` to be set. Without ``role_id``, the request follows the normal create path and fails if
          the role name already exists.

          When the role already exists, only mutable fields are updated. Attributes omitted from the request
          retain their current values. Set an attribute explicitly to false to disable it. ``identity_type``,
          ``auth_method``, and ``postgres_role`` retain their existing values. Omit these fields or supply
          their current values. A differing supplied value returns INVALID_PARAMETER_VALUE and rejects the
          entire request, including changes to mutable fields. ``membership_roles`` is overwritten, not
          merged. Leaving ``membership_roles`` empty clears all of the role's existing memberships, including
          ``DATABRICKS_SUPERUSER``. Always send the complete desired list of memberships when using this
          field.
        :param role_id: str (optional)
          The ID used to identify and manage the Role resource through the API. The Postgres role name is
          specified in ``spec.postgres_role``.

          This value should be 3-63 characters, start with a lowercase letter, end with a lowercase letter or
          digit, and contain only lowercase letters, digits, and hyphens.

          If role_id is not specified in the request, it is generated automatically.

        :returns: :class:`Operation`
        

    .. py:method:: create_snapshot(parent: str, snapshot: Snapshot, snapshot_id: str) -> CreateSnapshotOperation

        Creates a snapshot, an immutable point-in-time copy of a branch's data, within the project. Returns a
        long-running operation. Poll it until done is true; its response holds the new snapshot.

        :param parent: str
          The project in which to create the snapshot. Format: projects/{project_id}
        :param snapshot: :class:`Snapshot`
          The snapshot to create. Only ``spec`` is read from this message; the system sets the other fields.
        :param snapshot_id: str
          Client-chosen ID for the snapshot. It becomes the final segment of the snapshot resource name and
          cannot be changed after creation. The ID must be 3 to 63 characters long, start with a lowercase
          letter, end with a lowercase letter or digit, and contain only lowercase letters, digits, and
          hyphens.

        :returns: :class:`Operation`
        

    .. py:method:: create_synced_table(synced_table: SyncedTable, synced_table_id: str) -> CreateSyncedTableOperation

        Create a Synced Table. Creates the synced table in Unity Catalog and the Postgres table on the branch,
        and starts the pipeline that loads the initial data from the source table.

        :param synced_table: :class:`SyncedTable`
          The synced table to create. Its configuration is read from spec, and its name comes from
          synced_table_id.
        :param synced_table_id: str
          The ID to use for the Synced Table. This becomes the final component of the SyncedTable's resource
          name. ID is required and is the synced table name, containing (catalog, schema, table) tuple.
          Elements of the tuple are the UC entity names.

          Example: "{catalog}.{schema}.{table}"

          synced_table_id represents both of the following:

          1. An online VIEW virtual table in the Unity Catalog accessible via the Lakehouse Federation.
          2. Postgres table named "{table}" in schema "{schema}" in the connected Postgres database

        :returns: :class:`Operation`
        

    .. py:method:: delete_branch(name: str [, purge: Optional[bool]]) -> DeleteBranchOperation

        Deletes the specified database branch.

        :param name: str
          The full resource path of the branch to delete. Format: projects/{project_id}/branches/{branch_id}
        :param purge: bool (optional)
          If true, permanently delete the branch; if false, soft delete.

        :returns: :class:`Operation`
        

    .. py:method:: delete_catalog(name: str) -> DeleteCatalogOperation

        Deletes the catalog from Unity Catalog. The Postgres database and its tables remain in the branch, and
        the database can be registered again afterwards. Returns a long-running operation. Poll it until done
        is true.

        :param name: str
          The full resource path of the catalog to delete.

          Format: "catalogs/{catalog_id}".

        :returns: :class:`Operation`
        

    .. py:method:: delete_cdf_config(name: str [, force: Optional[bool]]) -> DeleteCdfConfigOperation

        Delete a CDF configuration and stop materializing the change data feed. When force=true, also drops
        the Delta tables in Unity Catalog. When force=false (default), the existing tables are preserved at
        their last state. Returns NOT_FOUND if the configuration does not exist. The returned operation is
        already done.

        :param name: str
          The resource name of the CdfConfig to delete. Format:
          projects/{project}/branches/{branch}/databases/{database}/cdf-configs/{cdf_config}
        :param force: bool (optional)
          When true, also drops the replicated Delta tables in Unity Catalog. When false (the default), the
          replicated tables are preserved at their last synced state.

        :returns: :class:`Operation`
        

    .. py:method:: delete_data_api(name: str) -> DeleteDataApiOperation

        Disable Data API for a database.

        :param name: str
          Resource name: projects/{project_id}/branches/{branch_id}/databases/{database_id}/data-api

        :returns: :class:`Operation`
        

    .. py:method:: delete_database(name: str) -> DeleteDatabaseOperation

        Deletes the specified Postgres database.

        :param name: str
          The resource name of the postgres database. Format:
          projects/{project_id}/branches/{branch_id}/databases/{database_id}

        :returns: :class:`Operation`
        

    .. py:method:: delete_endpoint(name: str) -> DeleteEndpointOperation

        Deletes the specified compute endpoint. Deletion is permanent. Only read-only endpoints can be deleted
        this way, because a branch's read-write endpoint is deleted together with the branch. To stop the
        compute costs of a read-write endpoint without deleting the branch, set ``spec.disabled`` to true.

        :param name: str
          The full resource path of the endpoint to delete. Format:
          projects/{project_id}/branches/{branch_id}/endpoints/{endpoint_id}

        :returns: :class:`Operation`
        

    .. py:method:: delete_migration(name: str) -> DeleteMigrationOperation

        Soft-deletes a migration.

        :param name: str
          Required. The migration resource name, in the format ``migrations/{migration}``.

        :returns: :class:`Operation`
        

    .. py:method:: delete_project(name: str [, purge: Optional[bool]]) -> DeleteProjectOperation

        Deletes the specified database project. By default the project is soft-deleted and can be restored
        with Undelete during its retention period; set ``purge`` to delete it permanently.

        :param name: str
          The full resource path of the project to delete. Format: projects/{project_id}
        :param purge: bool (optional)
          If true, permanently deletes the project and all of its data immediately. If false or unset, the
          project is soft-deleted: it stops accepting connections and is retained for 7 days, during which it
          can be restored with Undelete, and is then permanently deleted. Deleting an already soft-deleted
          project with ``purge`` set to true removes it immediately. See
          https://docs.databricks.com/aws/en/oltp/projects/manage-projects for details.

        :returns: :class:`Operation`
        

    .. py:method:: delete_role(name: str [, reassign_owned_to: Optional[str]]) -> DeleteRoleOperation

        Deletes the specified Postgres role.

        :param name: str
          The full resource path of the role to delete. Format:
          projects/{project_id}/branches/{branch_id}/roles/{role_id}
        :param reassign_owned_to: str (optional)
          Reassign objects. If this is set, all objects owned by the role are reassigned to the role specified
          in this parameter. The role must already exist. Format:
          projects/{project_id}/branches/{branch_id}/roles/{role_id}

          NOTE: setting this requires spinning up a compute to succeed, since it involves running SQL queries.

        :returns: :class:`Operation`
        

    .. py:method:: delete_snapshot(name: str) -> DeleteSnapshotOperation

        Deletes the specified snapshot. A deleted snapshot cannot be recovered. Returns a long-running
        operation. Poll it until done is true.

        :param name: str
          The resource name of the snapshot to delete. Format: projects/{project_id}/snapshots/{snapshot_id}

        :returns: :class:`Operation`
        

    .. py:method:: delete_synced_table(name: str) -> DeleteSyncedTableOperation

        Delete a Synced Table. Drops the Postgres table, removes the synced table from its pipeline, and
        deletes it from Unity Catalog. The pipeline itself is deleted when no other synced table uses it.

        :param name: str
          The Full resource name of the synced table, of the format
          "synced_tables/{catalog}.{schema}.{table}", where (catalog, schema, table) are the UC entity names.

        :returns: :class:`Operation`
        

    .. py:method:: generate_database_credential(endpoint: str [, claims: Optional[List[RequestedClaims]], expire_time: Optional[Timestamp], group_name: Optional[str], ttl: Optional[Duration]]) -> DatabaseCredential

        Generates a short-lived OAuth token for connecting to a Postgres endpoint. Use the token as the
        password and the caller's Databricks identity as the user name. The identity must have a corresponding
        Postgres role. When the request sets no expiration, the token expires after one hour. For connection
        steps, see https://docs.databricks.com/aws/en/oltp/projects/authentication.

        :param endpoint: str
          The endpoint resource name for which this credential will be generated. Format:
          projects/{project_id}/branches/{branch_id}/endpoints/{endpoint_id} The endpoint must exist in the
          caller's workspace.
        :param claims: List[:class:`RequestedClaims`] (optional)
          The returned token will be scoped to UC tables with the specified permissions. A token that carries
          claims cannot connect through the built-in connection pooler, so it needs a direct connection to the
          endpoint.
        :param expire_time: Timestamp (optional)
          Timestamp in UTC of when this credential should expire. Must be at least 300 seconds (5 minutes) and
          at most 1 hour from the current time.
        :param group_name: str (optional)
          The display name of a ``Databricks`` workspace group. When set, the returned credential is scoped to
          this group, so the caller connects directly as the group's Postgres role, and the role's Postgres
          grants apply. The caller must be a member of the group. When omitted, the credential is scoped to
          the caller's own identity.
        :param ttl: Duration (optional)
          The requested time-to-live for the generated credential token. Must be at least 300 seconds (5
          minutes) and at most 3600 seconds (1 hour).

        :returns: :class:`DatabaseCredential`
        

    .. py:method:: get_assessment(name: str) -> Assessment

        Gets a migration assessment run.

        :param name: str
          Required. The assessment resource name, in the format
          ``migrations/{migration}/assessments/{assessment}``.

        :returns: :class:`Assessment`
        

    .. py:method:: get_branch(name: str) -> Branch

        Retrieves information about the specified database branch.

        :param name: str
          The full resource path of the branch to retrieve. Format: projects/{project_id}/branches/{branch_id}

        :returns: :class:`Branch`
        

    .. py:method:: get_catalog(name: str) -> Catalog

        Gets the catalog with the given name. The status reports the Postgres database, project and branch
        that the catalog registers.

        :param name: str
          The full resource path of the catalog to retrieve.

          Format: "catalogs/{catalog_id}".

        :returns: :class:`Catalog`
        

    .. py:method:: get_cdf_config(name: str) -> CdfConfig

        Get a single Lakebase CDF configuration, including the source Postgres schema and target Unity Catalog
        schema. Returns NOT_FOUND if the configuration does not exist.

        :param name: str
          The resource name of the CdfConfig to retrieve. Format:
          projects/{project}/branches/{branch}/databases/{database}/cdf-configs/{cdf_config}

        :returns: :class:`CdfConfig`
        

    .. py:method:: get_cdf_status(name: str) -> CdfStatus

        Get the CDF status of a single table within a Lakebase CDF configuration, including its current state
        and the last committed position in the feed. Returns RESOURCE_DOES_NOT_EXIST if the table is not
        currently replicated under the configuration.

        :param name: str
          The resource name of the CdfStatus to retrieve. Format:
          projects/{project}/branches/{branch}/databases/{database}/cdf-configs/{cdf_config}/cdf-statuses/{cdf_status}

        :returns: :class:`CdfStatus`
        

    .. py:method:: get_data_api(name: str) -> DataApi

        Get Data API configuration for a database.

        :param name: str
          Resource name: projects/{project_id}/branches/{branch_id}/databases/{database_id}/data-api

        :returns: :class:`DataApi`
        

    .. py:method:: get_database(name: str) -> Database

        Retrieves information about the specified Postgres database.

        :param name: str
          The name of the Database to retrieve. Format:
          projects/{project_id}/branches/{branch_id}/databases/{database_id}

        :returns: :class:`Database`
        

    .. py:method:: get_endpoint(name: str) -> Endpoint

        Retrieves information about the specified compute endpoint, including its connection details and
        operational state.

        :param name: str
          The full resource path of the endpoint to retrieve. Format:
          projects/{project_id}/branches/{branch_id}/endpoints/{endpoint_id}

        :returns: :class:`Endpoint`
        

    .. py:method:: get_migration(name: str) -> Migration

        Gets a migration.

        :param name: str
          Required. The migration resource name, in the format ``migrations/{migration}``.

        :returns: :class:`Migration`
        

    .. py:method:: get_operation(name: str) -> Operation

        Retrieves the status of a long-running operation. Methods that create, update or delete Postgres
        resources, such as projects, branches and endpoints, return an operation. Pass the full operation name
        that such a call returned. While the operation runs, done is false. When it finishes, done is true and
        either response holds the result of the method or error explains why the operation failed or was
        cancelled.

        :param name: str
          The name of the operation resource.

        :returns: :class:`Operation`
        

    .. py:method:: get_project(name: str) -> Project

        Retrieves information about the specified database project.

        :param name: str
          The full resource path of the project to retrieve. Format: projects/{project_id}

        :returns: :class:`Project`
        

    .. py:method:: get_role(name: str) -> Role

        Retrieves information about the specified Postgres role, including its authentication method and
        permissions.

        :param name: str
          The full resource path of the role to retrieve. Format:
          projects/{project_id}/branches/{branch_id}/roles/{role_id}

        :returns: :class:`Role`
        

    .. py:method:: get_snapshot(name: str) -> Snapshot

        Retrieves information about the specified snapshot.

        :param name: str
          The resource name of the snapshot to retrieve. Format: projects/{project_id}/snapshots/{snapshot_id}

        :returns: :class:`Snapshot`
        

    .. py:method:: get_snapshot_schedule(name: str) -> SnapshotSchedule

        Retrieves the snapshot schedule for a branch. A branch with no configured schedule returns an empty
        schedule (not NOT_FOUND). Snapshots that the schedule takes are returned by List Snapshots along with
        the project's other snapshots.

        :param name: str
          The resource name of the branch's snapshot schedule. Format:
          projects/{project_id}/branches/{branch_id}/snapshot-schedule

        :returns: :class:`SnapshotSchedule`
        

    .. py:method:: get_synced_table(name: str) -> SyncedTable

        Get a Synced Table.

        :param name: str
          The Full resource name of the synced table. Format: "synced_tables/{catalog}.{schema}.{table}",
          where (catalog, schema, table) are the entity names in the Unity Catalog.

        :returns: :class:`SyncedTable`
        

    .. py:method:: list_assessments(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Assessment]

        Lists assessment runs for a migration.

        :param parent: str
          Required. The parent migration resource name, in the format ``migrations/{migration}``.
        :param page_size: int (optional)
          The maximum number of assessments to return. The server default is 100; values above 1000 are capped
          to 1000.
        :param page_token: str (optional)
          A page token from a previous call.

        :returns: Iterator over :class:`Assessment`
        

    .. py:method:: list_branches(parent: str [, page_size: Optional[int], page_token: Optional[str], show_deleted: Optional[bool]]) -> Iterator[Branch]

        Returns a paginated list of database branches in the project.

        :param parent: str
          The Project that owns this collection of branches. Format: projects/{project_id}
        :param page_size: int (optional)
          Upper bound for items returned. Cannot be negative.
        :param page_token: str (optional)
          Page token from a previous response. If not provided, returns the first page.
        :param show_deleted: bool (optional)
          Whether to include soft-deleted branches in the response. When true, deleted branches are included
          alongside active branches. Purged branches are never returned.

        :returns: Iterator over :class:`Branch`
        

    .. py:method:: list_cdf_configs(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[CdfConfig]

        List all CDF configurations for a Lakebase database. Each configuration maps a Postgres schema to a
        Unity Catalog schema where the change data feed is materialized.

        :param parent: str
          The parent database to list CdfConfigs for. Format:
          projects/{project}/branches/{branch}/databases/{database}
        :param page_size: int (optional)
          Maximum number of CdfConfigs to return. Defaults to 50 when unset or zero, and larger values are
          capped at 50. Negative values are rejected.
        :param page_token: str (optional)
          Pagination token returned by a previous ListCdfConfigs call. Empty on the first page.

        :returns: Iterator over :class:`CdfConfig`
        

    .. py:method:: list_cdf_statuses(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[CdfStatus]

        List the per-table CDF statuses within a Lakebase CDF configuration. Each status shows whether a
        table's change data feed is snapshotting, streaming, or skipped.

        :param parent: str
          The parent CdfConfig to list CdfStatuses for. Format:
          projects/{project}/branches/{branch}/databases/{database}/cdf-configs/{cdf_config}
        :param page_size: int (optional)
          Maximum number of CdfStatuses to return. Defaults to 100 when unset or zero, and larger values are
          capped at the server's maximum page size. Negative values are rejected.
        :param page_token: str (optional)
          Pagination token returned by a previous ListCdfStatuses call. Empty on the first page.

        :returns: Iterator over :class:`CdfStatus`
        

    .. py:method:: list_databases(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Database]

        Returns a list of Postgres databases in the branch.

        :param parent: str
          The Branch that owns this collection of databases. Format:
          projects/{project_id}/branches/{branch_id}
        :param page_size: int (optional)
          Upper bound for items returned.
        :param page_token: str (optional)
          Pagination token to go to the next page of Databases. Requests first page if absent.

        :returns: Iterator over :class:`Database`
        

    .. py:method:: list_endpoints(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Endpoint]

        Lists the compute endpoints in the branch, including its read-write endpoint and any read-only
        endpoints.

        :param parent: str
          The Branch that owns this collection of endpoints. Format:
          projects/{project_id}/branches/{branch_id}
        :param page_size: int (optional)
          Upper bound for the number of endpoints returned. If set, the value must be at least 10.
        :param page_token: str (optional)
          Page token from a previous response. If not provided, returns the first page.

        :returns: Iterator over :class:`Endpoint`
        

    .. py:method:: list_migrations( [, page_size: Optional[int], page_token: Optional[str], show_deleted: Optional[bool]]) -> Iterator[Migration]

        Lists migrations in the workspace.

        :param page_size: int (optional)
          The maximum number of migrations to return. The server default is 100; values above 1000 are capped
          to 1000.
        :param page_token: str (optional)
          A page token from a previous call.
        :param show_deleted: bool (optional)
          Whether to include soft-deleted migrations in the response. Hard-deleted and already-purged
          migrations are never returned.

        :returns: Iterator over :class:`Migration`
        

    .. py:method:: list_projects( [, page_size: Optional[int], page_token: Optional[str], show_deleted: Optional[bool]]) -> Iterator[Project]

        Returns a paginated list of database projects in the workspace that the user has permission to access.

        :param page_size: int (optional)
          The requested number of projects in one page. Cannot be negative. If not set or 0, the default is
          10. A value above 100 is lowered to 100 without an error. A page can contain fewer projects, or
          none, while ``next_page_token`` is set; keep reading pages until ``next_page_token`` is empty. A
          page can contain more projects than this number when several projects were created at the same time.
        :param page_token: str (optional)
          Page token from a previous response. If not provided, returns the first page.
        :param show_deleted: bool (optional)
          Whether to include soft-deleted projects in the response. When true, soft-deleted projects are
          included alongside active projects. Hard-deleted and already-purged projects are never returned.

        :returns: Iterator over :class:`Project`
        

    .. py:method:: list_roles(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Role]

        Returns a paginated list of Postgres roles in the branch.

        :param parent: str
          The Branch that owns this collection of roles. Format: projects/{project_id}/branches/{branch_id}
        :param page_size: int (optional)
          Upper bound for items returned. Cannot be negative.
        :param page_token: str (optional)
          Page token from a previous response. If not provided, returns the first page.

        :returns: Iterator over :class:`Role`
        

    .. py:method:: list_snapshots(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Snapshot]

        Returns a paginated list of snapshots in the project.

        :param parent: str
          The project that owns the snapshots. Format: projects/{project_id}
        :param page_size: int (optional)
          Maximum number of snapshots to return per page.
        :param page_token: str (optional)
          Page token from a previous response; omit for the first page.

        :returns: Iterator over :class:`Snapshot`
        

    .. py:method:: reveal_role_password(name: str) -> RevealRolePasswordResponse

        Reveals the current password for a password-authenticated Postgres role.

        :param name: str
          The full resource path of the role whose password should be revealed. Format:
          projects/{project_id}/branches/{branch_id}/roles/{role_id}

        :returns: :class:`RevealRolePasswordResponse`
        

    .. py:method:: start_migration(name: str) -> StartMigrationOperation

        Starts the assessed migration named in the request, moving it from READY_TO_START into execution. Its
        first phase, SCHEMA_LOAD, creates the target databases, roles, and schema on the migration's target
        Lakebase branch without copying any table data, ahead of INITIAL_DATA_LOAD.

        :param name: str
          Required. The migration resource name, in the format ``migrations/{migration}``.

        :returns: :class:`Operation`
        

    .. py:method:: undelete_branch(name: str) -> UndeleteBranchOperation

        Undeletes the specified database branch.

        :param name: str
          The full resource path of the branch to undelete. Format: projects/{project_id}/branches/{branch_id}

        :returns: :class:`Operation`
        

    .. py:method:: undelete_migration(name: str) -> UndeleteMigrationOperation

        Restores a soft-deleted migration before it is permanently purged.

        :param name: str
          Required. The migration resource name, in the format ``migrations/{migration}``.

        :returns: :class:`Operation`
        

    .. py:method:: undelete_project(name: str) -> UndeleteProjectOperation

        Restores a soft-deleted project together with its branches and their data, compute endpoints, Postgres
        databases and roles, project settings, and permissions. A project can be restored until its
        ``purge_time``; after that it is permanently deleted and cannot be recovered.

        :param name: str
          The full resource path of the project to undelete. Format: projects/{project_id}

        :returns: :class:`Operation`
        

    .. py:method:: update_branch(name: str, branch: Branch, update_mask: FieldMask) -> UpdateBranchOperation

        Updates the specified database branch. You can set this branch as the project's default branch, or
        protect/unprotect it.

        :param name: str
          Output only. The full resource path of the branch. Format:
          projects/{project_id}/branches/{branch_id}
        :param branch: :class:`Branch`
          The Branch to update.

          The branch's ``name`` field is used to identify the branch to update. Format:
          projects/{project_id}/branches/{branch_id}
        :param update_mask: FieldMask
          The list of fields to update.

        :returns: :class:`Operation`
        

    .. py:method:: update_data_api(name: str, data_api: DataApi, update_mask: FieldMask) -> UpdateDataApiOperation

        Update Data API configuration for a database.

        :param name: str
          Resource name: projects/{project_id}/branches/{branch_id}/databases/{database_id}/data-api
        :param data_api: :class:`DataApi`
          The Data API configuration to update. The data_api's ``name`` field identifies the resource.
        :param update_mask: FieldMask
          The list of fields to update.

        :returns: :class:`Operation`
        

    .. py:method:: update_database(name: str, database: Database, update_mask: FieldMask) -> UpdateDatabaseOperation

        Updates the specified Postgres database. Only the fields named in ``update_mask`` change.

        :param name: str
          The resource name of the database. Format:
          projects/{project_id}/branches/{branch_id}/databases/{database_id}
        :param database: :class:`Database`
          The Database to update.

          The database's ``name`` field is used to identify the database to update. Format:
          projects/{project_id}/branches/{branch_id}/databases/{database_id}
        :param update_mask: FieldMask
          The list of fields to update. The updatable fields are ``spec.role`` and ``spec.postgres_database``.

        :returns: :class:`Operation`
        

    .. py:method:: update_endpoint(name: str, endpoint: Endpoint, update_mask: FieldMask) -> UpdateEndpointOperation

        Updates the configuration of the specified compute endpoint. Only the ``spec`` fields named in
        ``update_mask`` change, and ``spec.endpoint_type`` cannot be changed. The endpoint keeps its hostnames
        across updates, so existing connection strings stay valid.

        :param name: str
          Output only. The full resource path of the endpoint. Format:
          projects/{project_id}/branches/{branch_id}/endpoints/{endpoint_id}
        :param endpoint: :class:`Endpoint`
          The Endpoint to update.

          The endpoint's ``name`` field is used to identify the endpoint to update. Format:
          projects/{project_id}/branches/{branch_id}/endpoints/{endpoint_id}
        :param update_mask: FieldMask
          The fields to update, as paths relative to the endpoint, for example
          ``spec.autoscaling_limit_max_cu``. Pass ``spec`` to update every field that is set in ``spec``. Only
          fields under ``spec`` can be updated. To change the suspension setting, include ``spec.suspension``
          or the specific suspension field.

        :returns: :class:`Operation`
        

    .. py:method:: update_migration(name: str, migration: Migration, update_mask: FieldMask) -> UpdateMigrationOperation

        Updates user-owned migration configuration.

        :param name: str
          The migration resource name, in the format ``migrations/{migration}``.
        :param migration: :class:`Migration`
          Required. The migration containing the user-owned fields to update.
        :param update_mask: FieldMask
          Required. The fields to update.

        :returns: :class:`Operation`
        

    .. py:method:: update_project(name: str, project: Project, update_mask: FieldMask) -> UpdateProjectOperation

        Updates the configuration of the specified database project. Only the fields named in ``update_mask``
        change.

        :param name: str
          Output only. The full resource path of the project. Format: projects/{project_id}
        :param project: :class:`Project`
          The Project to update.

          The project's ``name`` field is used to identify the project to update. Format:
          projects/{project_id}
        :param update_mask: FieldMask
          The fields to update, as paths relative to the project, for example ``spec.display_name``. Pass
          ``*`` to update every field that is set in the request. Only fields under ``spec`` can be updated.

        :returns: :class:`Operation`
        

    .. py:method:: update_role(name: str, role: Role, update_mask: FieldMask) -> UpdateRoleOperation

        Updates the mutable fields of a Postgres role for a branch.

        The fields ``spec.identity_type``, ``spec.auth_method``, and ``spec.postgres_role`` are fixed when the
        role is created. UpdateRole ignores values supplied for these fields in the request body and retains
        their existing values. Explicitly naming one of these fields in ``update_mask`` returns an
        INVALID_PARAMETER_VALUE error.

        :param name: str
          Output only. The full resource path of the role. Format:
          projects/{project_id}/branches/{branch_id}/roles/{role_id}
        :param role: :class:`Role`
          The Postgres Role to update.

          The role's ``name`` field is used to identify the role to update. Format:
          projects/{project_id}/branches/{branch_id}/roles/{role_id}
        :param update_mask: FieldMask
          The list of fields to update. Supported fields are ``spec.membership_roles``,
          ``spec.attributes.createdb``, ``spec.attributes.createrole``, and ``spec.attributes.bypassrls``.

          ``spec.identity_type``, ``spec.auth_method``, and ``spec.postgres_role`` cannot be changed.
          Including an immutable field as an explicit path in update_mask returns INVALID_PARAMETER_VALUE.
          With ``*`` or masks containing only mutable fields, supplied values for these immutable fields are
          ignored. ``*`` by itself selects all supported mutable fields. For this mask, all three attributes
          (``createdb``, ``createrole``, and ``bypassrls``) must be supplied; omitting any returns an
          INVALID_PARAMETER_VALUE error. The ``*`` mask replaces ``membership_roles``. Omitting it or
          supplying an empty list clears all memberships, including ``DATABRICKS_SUPERUSER``.

        :returns: :class:`Operation`
        

    .. py:method:: update_snapshot_schedule(name: str, snapshot_schedule: SnapshotSchedule, update_mask: FieldMask) -> UpdateSnapshotScheduleOperation

        Sets the snapshot schedule for a branch. The ``schedule`` field is replaced wholesale; an empty
        schedule disables automatic snapshots. The caller needs CAN_MANAGE permission on the project.

        :param name: str
          The resource name of the branch's snapshot schedule. Format:
          projects/{project_id}/branches/{branch_id}/snapshot-schedule
        :param snapshot_schedule: :class:`SnapshotSchedule`
          The snapshot schedule to set. Its ``name`` identifies the branch. Format:
          projects/{project_id}/branches/{branch_id}/snapshot-schedule
        :param update_mask: FieldMask
          Fields to update. The only updatable path is ``schedule``, which replaces the entire set of
          cadences.

        :returns: :class:`Operation`
        

    .. py:method:: update_synced_table(name: str, synced_table: SyncedTable, update_mask: FieldMask) -> UpdateSyncedTableOperation

        Update a Synced Table.

        :param name: str
          The full resource name of the synced table, where (catalog, schema, table) are the Unity Catalog
          names of the synced table.

          Format: "synced_tables/{catalog}.{schema}.{table}".

          For the corresponding source table in Unity Catalog, look for the "source_table_full_name"
          attribute.
        :param synced_table: :class:`SyncedTable`
        :param update_mask: FieldMask
          The list of fields to update. Updatable paths include spec.accelerated_sync and *.

        :returns: :class:`Operation`
        