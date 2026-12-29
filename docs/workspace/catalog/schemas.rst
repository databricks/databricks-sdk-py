``w.schemas``: Schemas
======================
.. currentmodule:: databricks.sdk.service.catalog

.. py:class:: SchemasAPI

    A schema (also called a database) is the second layer of Unity Catalog’s three-level namespace. A schema
    organizes tables, views, and functions. To access (or list) a table or view in a schema, users must have
    the USE_SCHEMA data permission on the schema and its parent catalog, and they must have the SELECT
    permission on the table or view.

    .. py:method:: create(name: str, catalog_name: str [, comment: Optional[str], custom_max_retention_hours: Optional[int], properties: Optional[Dict[str, str]], secret_storage: Optional[SchemaInfoSchemaSecretStorage], storage_root: Optional[str]]) -> SchemaInfo


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            new_catalog = w.catalogs.create(name=f"sdk-{time.time_ns()}")
            
            created = w.schemas.create(name=f"sdk-{time.time_ns()}", catalog_name=new_catalog.name)
            
            # cleanup
            w.catalogs.delete(name=new_catalog.name, force=True)
            w.schemas.delete(full_name=created.full_name)

        Creates a new schema for catalog in the Metastore. The caller must be a metastore admin, or have the
        **CREATE_SCHEMA** privilege in the parent catalog.

        :param name: str
          Name of schema, relative to parent catalog.
        :param catalog_name: str
          Name of parent catalog.
        :param comment: str (optional)
          User-provided free-form text description.
        :param custom_max_retention_hours: int (optional)
          Dropped objects in the schema remain recoverable for this number of hours before they are
          permanently purged. The value must be 0 or within the range allowed for the metastore. Schemas that
          do not set their own value inherit the parent catalog's value.
        :param properties: Dict[str,str] (optional)
          A map of key-value properties attached to the securable.
        :param secret_storage: :class:`SchemaInfoSchemaSecretStorage` (optional)
          Secret storage for a schema directly under a catalog. Create returns the resolved storage,
          defaulting to managed when omitted. Nested schemas reject this setting and omit it on Create. A full
          GetSchema returns the external binding or a recorded explicit MANAGED selection. It omits an
          implicit managed default.

          On update, omitting this field preserves the binding. An empty object or STORAGE_TYPE_UNSPECIFIED
          without a connection name resets storage to the managed default. To request managed storage
          explicitly, set storage_type to STORAGE_TYPE_MANAGED. Switching from managed to external checks that
          the schema's secret store is empty. After switching between external connections, earlier imports
          can remain visible until reconciliation. Switching to managed hides imported Unity Catalog entries.
          Reads can remove those entries, and remaining entries can prevent switching back. Reimport creates
          new entries with new IDs, so direct grants must be reapplied. Values remain in the external secret
          manager.
        :param storage_root: str (optional)
          Managed tables and volumes in the schema are stored under this storage root URL. The path must be
          inside an external location on which the caller has the CREATE MANAGED STORAGE privilege. If
          omitted, managed data is stored under the parent catalog's storage root, or under the metastore's
          root storage location when the catalog has none. Schemas in Delta Sharing catalogs cannot have a
          storage root, and schemas in a federated Hive metastore catalog must set one.

        :returns: :class:`SchemaInfo`
        

    .. py:method:: delete(full_name: str [, force: Optional[bool]])

        Deletes the specified schema from the parent catalog. The caller must be the owner of the schema or an
        owner of the parent catalog.

        :param full_name: str
          Full name of the schema, in the form catalog_name.schema_name.
        :param force: bool (optional)
          Force deletion even if the schema is not empty.


        

    .. py:method:: get(full_name: str [, include_browse: Optional[bool]]) -> SchemaInfo


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            new_catalog = w.catalogs.create(name=f"sdk-{time.time_ns()}")
            
            created = w.schemas.create(name=f"sdk-{time.time_ns()}", catalog_name=new_catalog.name)
            
            _ = w.schemas.get(full_name=created.full_name)
            
            # cleanup
            w.catalogs.delete(name=new_catalog.name, force=True)
            w.schemas.delete(full_name=created.full_name)

        Gets the specified schema within the metastore. The caller must be a metastore admin, the owner of the
        schema, or a user that has the **USE_SCHEMA** privilege on the schema.

        :param full_name: str
          Full name of the schema, in the form catalog_name.schema_name.
        :param include_browse: bool (optional)
          Whether to return the schema when the principal can only access selective metadata for it through
          the BROWSE privilege. The response then has browse_only set to true.

        :returns: :class:`SchemaInfo`
        

    .. py:method:: list(catalog_name: str [, include_browse: Optional[bool], max_results: Optional[int], page_token: Optional[str]]) -> Iterator[SchemaInfo]


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            new_catalog = w.catalogs.create(name=f"sdk-{time.time_ns()}")
            
            all = w.schemas.list(catalog_name=new_catalog.name)
            
            # cleanup
            w.catalogs.delete(name=new_catalog.name, force=True)

        Gets an array of schemas for a catalog in the metastore. If the caller is the metastore admin or the
        owner of the parent catalog, all schemas for the catalog will be retrieved. Otherwise, only schemas
        owned by the caller (or for which the caller has the **USE_SCHEMA** privilege) will be retrieved.
        There is no guarantee of a specific ordering of the elements in the array.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param catalog_name: str
          Parent catalog for schemas of interest.
        :param include_browse: bool (optional)
          Whether to include schemas for which the principal can only access selective metadata through the
          BROWSE privilege. Such schemas are returned with browse_only set to true.
        :param max_results: int (optional)
          Maximum number of schemas to return. If not set, all the schemas are returned (not recommended).

          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value less than 0, an invalid parameter error is returned;
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`SchemaInfo`
        

    .. py:method:: update(full_name: str [, comment: Optional[str], custom_max_retention_hours: Optional[int], enable_predictive_optimization: Optional[EnablePredictiveOptimization], new_name: Optional[str], owner: Optional[str], properties: Optional[Dict[str, str]], secret_storage: Optional[SchemaInfoSchemaSecretStorage]]) -> SchemaInfo


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            new_catalog = w.catalogs.create(name=f"sdk-{time.time_ns()}")
            
            created = w.schemas.create(name=f"sdk-{time.time_ns()}", catalog_name=new_catalog.name)
            
            _ = w.schemas.update(full_name=created.full_name, comment=f"sdk-{time.time_ns()}")
            
            # cleanup
            w.catalogs.delete(name=new_catalog.name, force=True)
            w.schemas.delete(full_name=created.full_name)

        Updates a schema for a catalog. The caller must be the owner of the schema or a metastore admin. If
        the caller is a metastore admin, only the **owner** field can be changed in the update. If the
        **name** field must be updated, the caller must be a metastore admin or have the **CREATE_SCHEMA**
        privilege on the parent catalog.

        :param full_name: str
          Full name of the schema, in the form catalog_name.schema_name.
        :param comment: str (optional)
          User-provided free-form text description.
        :param custom_max_retention_hours: int (optional)
          Dropped objects in the schema remain recoverable for this number of hours before they are
          permanently purged. The value must be 0 or within the range allowed for the metastore. Schemas that
          do not set their own value inherit the parent catalog's value.
        :param enable_predictive_optimization: :class:`EnablePredictiveOptimization` (optional)
          Whether predictive optimization is enabled for this schema and the objects under it. Valid values
          are ENABLE, DISABLE, and INHERIT, where INHERIT applies the parent catalog's setting. New schemas
          start as INHERIT. It cannot be set when creating a schema; use the update method instead.
        :param new_name: str (optional)
          New name for the schema.
        :param owner: str (optional)
          The user or group that owns the schema. The creator becomes the owner, and the owner can be changed
          only through the update method.
        :param properties: Dict[str,str] (optional)
          A map of key-value properties attached to the securable.
        :param secret_storage: :class:`SchemaInfoSchemaSecretStorage` (optional)
          Secret storage for a schema directly under a catalog. Create returns the resolved storage,
          defaulting to managed when omitted. Nested schemas reject this setting and omit it on Create. A full
          GetSchema returns the external binding or a recorded explicit MANAGED selection. It omits an
          implicit managed default.

          On update, omitting this field preserves the binding. An empty object or STORAGE_TYPE_UNSPECIFIED
          without a connection name resets storage to the managed default. To request managed storage
          explicitly, set storage_type to STORAGE_TYPE_MANAGED. Switching from managed to external checks that
          the schema's secret store is empty. After switching between external connections, earlier imports
          can remain visible until reconciliation. Switching to managed hides imported Unity Catalog entries.
          Reads can remove those entries, and remaining entries can prevent switching back. Reimport creates
          new entries with new IDs, so direct grants must be reapplied. Values remain in the external secret
          manager.

        :returns: :class:`SchemaInfo`
        