``w.registered_models``: Registered Models
==========================================
.. currentmodule:: databricks.sdk.service.catalog

.. py:class:: RegisteredModelsAPI

    Databricks provides a hosted version of MLflow Model Registry in Unity Catalog. Models in Unity Catalog
    provide centralized access control, auditing, lineage, and discovery of ML models across Databricks
    workspaces.

    An MLflow registered model resides in the third layer of Unity Catalog’s three-level namespace.
    Registered models contain model versions, which correspond to actual ML models (MLflow models). Creating
    new model versions requires use of the MLflow Python client. After model versions are created, you can
    load them for batch inference using MLflow Python client APIs, or deploy them for real-time serving using
    Databricks Model Serving.

    All operations on registered models and model versions require USE_CATALOG permissions on the enclosing
    catalog and USE_SCHEMA permissions on the enclosing schema. In addition, the following additional
    privileges are required for various operations:

    - To create a registered model, users must additionally have the CREATE_MODEL permission on the target
      schema.
    - To view registered model or model version metadata, model version data files, or invoke a model version,
      users must additionally have the EXECUTE permission on the registered model
    - To update registered model or model version tags, users must additionally have APPLY TAG permissions on
      the registered model
    - To update other registered model or model version metadata (comments, aliases) create a new model
      version, or update permissions on the registered model, users must be owners of the registered model.

    Note: The securable type for models is FUNCTION. When using REST APIs (for example, tagging, grants) that
    specify a securable type, use FUNCTION as the securable type.

    .. py:method:: create( [, aliases: Optional[List[RegisteredModelAlias]], browse_only: Optional[bool], catalog_name: Optional[str], comment: Optional[str], created_at: Optional[int], created_by: Optional[str], full_name: Optional[str], metastore_id: Optional[str], name: Optional[str], owner: Optional[str], schema_name: Optional[str], storage_location: Optional[str], updated_at: Optional[int], updated_by: Optional[str]]) -> RegisteredModelInfo

        Creates a new registered model in Unity Catalog.

        File storage for model versions in the registered model will be located in the default location which
        is specified by the parent schema, or the parent catalog, or the Metastore.

        For registered model creation to succeed, the user must satisfy the following conditions:

        - The caller must be a metastore admin, or be the owner of the parent catalog and schema, or have the
          **USE_CATALOG** privilege on the parent catalog and the **USE_SCHEMA** privilege on the parent
          schema.
        - The caller must have the **CREATE MODEL** or **CREATE FUNCTION** privilege on the parent schema.

        :param aliases: List[:class:`RegisteredModelAlias`] (optional)
          List of aliases associated with the registered model
        :param browse_only: bool (optional)
          Indicates whether the principal is limited to retrieving metadata for the associated object through
          the BROWSE privilege when include_browse is enabled in the request.
        :param catalog_name: str (optional)
          The name of the catalog where the schema and the registered model reside
        :param comment: str (optional)
          The comment attached to the registered model
        :param created_at: int (optional)
          Creation timestamp of the registered model in milliseconds since the Unix epoch
        :param created_by: str (optional)
          The identifier of the user who created the registered model
        :param full_name: str (optional)
          The three-level (fully qualified) name of the registered model
        :param metastore_id: str (optional)
          The unique identifier of the metastore
        :param name: str (optional)
          The name of the registered model
        :param owner: str (optional)
          The identifier of the user who owns the registered model
        :param schema_name: str (optional)
          The name of the schema where the registered model resides
        :param storage_location: str (optional)
          The storage location on the cloud under which model version data files are stored
        :param updated_at: int (optional)
          Last-update timestamp of the registered model in milliseconds since the Unix epoch
        :param updated_by: str (optional)
          The identifier of the user who updated the registered model last time

        :returns: :class:`RegisteredModelInfo`
        

    .. py:method:: delete(full_name: str)

        Deletes a registered model and all its model versions from the specified parent catalog and schema.

        The caller must be a metastore admin or an owner of the registered model. For the latter case, the
        caller must also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the
        **USE_SCHEMA** privilege on the parent schema.

        :param full_name: str
          The three-level (fully qualified) name of the registered model


        

    .. py:method:: delete_alias(full_name: str, alias: str)

        Deletes a registered model alias.

        The caller must be a metastore admin or an owner of the registered model. For the latter case, the
        caller must also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the
        **USE_SCHEMA** privilege on the parent schema.

        :param full_name: str
          The three-level (fully qualified) name of the registered model
        :param alias: str
          The name of the alias, at most 255 characters. Names in the form v followed by a number are
          reserved.


        

    .. py:method:: get(full_name: str [, include_aliases: Optional[bool], include_browse: Optional[bool]]) -> RegisteredModelInfo

        Get a registered model.

        The caller must be a metastore admin or an owner of (or have the **EXECUTE** privilege on) the
        registered model. For the latter case, the caller must also be the owner or have the **USE_CATALOG**
        privilege on the parent catalog and the **USE_SCHEMA** privilege on the parent schema.

        :param full_name: str
          The three-level (fully qualified) name of the registered model
        :param include_aliases: bool (optional)
          Whether to include registered model aliases in the response
        :param include_browse: bool (optional)
          Whether to include registered models in the response for which the principal can only access
          selective metadata for

        :returns: :class:`RegisteredModelInfo`
        

    .. py:method:: list( [, catalog_name: Optional[str], include_browse: Optional[bool], max_results: Optional[int], page_token: Optional[str], schema_name: Optional[str]]) -> Iterator[RegisteredModelInfo]

        List registered models. You can list registered models under a particular schema, or list all
        registered models in the current metastore.

        The returned models are filtered based on the privileges of the calling user. For example, the
        metastore admin is able to list all the registered models. A regular user needs to be the owner or
        have the **EXECUTE** privilege on the registered model to receive the registered models in the
        response. For the latter case, the caller must also be the owner or have the **USE_CATALOG** privilege
        on the parent catalog and the **USE_SCHEMA** privilege on the parent schema.

        There is no guarantee of a specific ordering of the elements in the response.

        PAGINATION BEHAVIOR: The API is by default paginated, a page may contain zero results while still
        providing a next_page_token. Clients must continue reading pages until next_page_token is absent,
        which is the only indication that the end of results has been reached.

        :param catalog_name: str (optional)
          The identifier of the catalog under which to list registered models. If specified, schema_name must
          be specified.
        :param include_browse: bool (optional)
          Whether to include registered models in the response for which the principal can only access
          selective metadata for
        :param max_results: int (optional)
          Max number of registered models to return.

          If both catalog and schema are specified:

          - when max_results is not specified, the page length is set to a server configured value (10000, as
            of 4/2/2024).
          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value (10000, as of 4/2/2024);
          - when set to 0, the page length is set to a server configured value (10000, as of 4/2/2024);
          - when set to a value less than 0, an invalid parameter error is returned;

          If neither schema nor catalog is specified:

          - when max_results is not specified, the page length is set to a server configured value (100, as of
            4/2/2024).
          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value (1000, as of 4/2/2024);
          - when set to 0, the page length is set to a server configured value (100, as of 4/2/2024);
          - when set to a value less than 0, an invalid parameter error is returned;
        :param page_token: str (optional)
          Opaque token to send for the next page of results (pagination).
        :param schema_name: str (optional)
          The identifier of the schema under which to list registered models. If specified, catalog_name must
          be specified.

        :returns: Iterator over :class:`RegisteredModelInfo`
        

    .. py:method:: set_alias(full_name: str, alias: str, version_num: int) -> RegisteredModelAlias

        Set an alias on the specified registered model. If the alias already exists, it is moved to the given
        model version, which must have the READY status.

        The caller must be a metastore admin or an owner of the registered model. For the latter case, the
        caller must also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the
        **USE_SCHEMA** privilege on the parent schema.

        :param full_name: str
          The three-level (fully qualified) name of the registered model
        :param alias: str
          The name of the alias, at most 255 characters. Names in the form v followed by a number are
          reserved.
        :param version_num: int
          The version number of the model version that the alias points to. It must be at least 1.

        :returns: :class:`RegisteredModelAlias`
        

    .. py:method:: update(full_name: str [, aliases: Optional[List[RegisteredModelAlias]], browse_only: Optional[bool], catalog_name: Optional[str], comment: Optional[str], created_at: Optional[int], created_by: Optional[str], metastore_id: Optional[str], name: Optional[str], new_name: Optional[str], owner: Optional[str], schema_name: Optional[str], storage_location: Optional[str], updated_at: Optional[int], updated_by: Optional[str]]) -> RegisteredModelInfo

        Updates the specified registered model.

        The caller must be a metastore admin or an owner of the registered model. For the latter case, the
        caller must also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the
        **USE_SCHEMA** privilege on the parent schema.

        Currently only the name, the owner or the comment of the registered model can be updated.

        :param full_name: str
          The three-level (fully qualified) name of the registered model
        :param aliases: List[:class:`RegisteredModelAlias`] (optional)
          List of aliases associated with the registered model
        :param browse_only: bool (optional)
          Indicates whether the principal is limited to retrieving metadata for the associated object through
          the BROWSE privilege when include_browse is enabled in the request.
        :param catalog_name: str (optional)
          The name of the catalog where the schema and the registered model reside
        :param comment: str (optional)
          The comment attached to the registered model
        :param created_at: int (optional)
          Creation timestamp of the registered model in milliseconds since the Unix epoch
        :param created_by: str (optional)
          The identifier of the user who created the registered model
        :param metastore_id: str (optional)
          The unique identifier of the metastore
        :param name: str (optional)
          The name of the registered model
        :param new_name: str (optional)
          New name for the registered model.
        :param owner: str (optional)
          The identifier of the user who owns the registered model
        :param schema_name: str (optional)
          The name of the schema where the registered model resides
        :param storage_location: str (optional)
          The storage location on the cloud under which model version data files are stored
        :param updated_at: int (optional)
          Last-update timestamp of the registered model in milliseconds since the Unix epoch
        :param updated_by: str (optional)
          The identifier of the user who updated the registered model last time

        :returns: :class:`RegisteredModelInfo`
        