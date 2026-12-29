``w.lakewatch``: Lakewatch.v1
=============================
.. currentmodule:: databricks.sdk.service.lakewatch

.. py:class:: LakewatchAPI

    Manage Lakewatch: security-analytics data sources, detection rules, and per-catalog configuration.

    .. py:method:: create_datasource(datasource: Datasource) -> Datasource

        Creates a new datasource.

        :param datasource: :class:`Datasource`

        :returns: :class:`Datasource`
        

    .. py:method:: create_parser(parser: Parser) -> Parser

        Creates a parser and its first version in one call.

        :param parser: :class:`Parser`
          The parser to create. ``spec`` and ``description`` become version 1.

        :returns: :class:`Parser`
        

    .. py:method:: create_parser_version(parent: str, parser_version: ParserVersion) -> ParserVersion

        Appends a new immutable version, advancing the parser's latest-version pointer. This is how a parser
        is edited; versions are never changed in place.

        :param parent: str
          Resource name of the parser to append a version to. Format: ``parsers/{parser_id}``.
        :param parser_version: :class:`ParserVersion`
          The version to append.

        :returns: :class:`ParserVersion`
        

    .. py:method:: create_rule(rule: Rule) -> Rule

        Creates a new rule.

        :param rule: :class:`Rule`
          The rule to create. Server-assigned fields (``name``, ``rule_id``, timestamps, ``etag``, …) are
          ignored on the request.

        :returns: :class:`Rule`
        

    .. py:method:: delete_datasource(name: str)

        Deletes a datasource by its resource name. Lakewatch doesn't drop the tables it wrote. When it deletes
        a pipeline that ran the datasource, it doesn't ask to keep the pipeline's tables, so they are kept
        only where deleting a pipeline keeps its tables by default.

        :param name: str


        

    .. py:method:: delete_parser(name: str)

        Deletes a parser and all of its versions. Refused while any data source references it.

        :param name: str
          Resource name of the parser. Format: ``parsers/{parser_id}``.


        

    .. py:method:: delete_parser_version(name: str)

        Deletes one version of a parser. Returns NOT_FOUND when the parser or the version does not exist, and
        a conflict (HTTP 409) only while a data source references the version. Deleting the last version
        leaves the parser in place with no versions.

        :param name: str
          Resource name of the version. Format: ``parsers/{parser_id}/versions/{version}``, where
          ``{version}`` is a version number written without sign or leading zeros, such as ``3``. Unlike
          GetParserVersion, the alias ``latest`` and forms such as ``007`` or ``+3`` are rejected, so a delete
          always names one fixed version.


        

    .. py:method:: delete_rule(name: str)

        Deletes a rule by its resource name.

        :param name: str
          Resource name of the rule to delete. Format: ``rules/{rule_id}``.


        

    .. py:method:: get_alert_config(name: str) -> AlertConfig

        Returns the alert delivery configuration for a catalog.

        :param name: str

        :returns: :class:`AlertConfig`
        

    .. py:method:: get_builtin_parser(name: str) -> BuiltinParser

        Returns a built-in parser's identity and latest-version pointer. Does not return the spec.

        :param name: str
          Resource name. Format: ``builtin-parsers/{parser_id}``.

        :returns: :class:`BuiltinParser`
        

    .. py:method:: get_builtin_parser_version(name: str) -> BuiltinParserVersion

        Returns one version of a built-in parser, including its spec.

        :param name: str
          Resource name of the version. Format: ``builtin-parsers/{parser_id}/versions/{version}``, where
          ``{version}`` is either a version number or the alias ``latest``.

        :returns: :class:`BuiltinParserVersion`
        

    .. py:method:: get_common_config(name: str) -> CommonConfig

        Returns the common Lakewatch configuration for a catalog.

        :param name: str

        :returns: :class:`CommonConfig`
        

    .. py:method:: get_content_library_rule(name: str) -> ContentLibraryRule

        Returns one Content Library rule by name, with every field including ``template``.

        :param name: str
          Resource name. Format: ``content-library/rules/{content_resource_id}``.

        :returns: :class:`ContentLibraryRule`
        

    .. py:method:: get_datasource(name: str) -> Datasource

        Returns a single datasource by its resource name.

        :param name: str

        :returns: :class:`Datasource`
        

    .. py:method:: get_datasource_config(name: str) -> DatasourceConfig

        Returns the datasource ingestion configuration for a catalog.

        :param name: str

        :returns: :class:`DatasourceConfig`
        

    .. py:method:: get_parser(name: str) -> Parser

        Returns a parser's identity and latest-version pointer. Does not return the spec; read a spec with
        GetParserVersion.

        :param name: str
          Resource name of the parser. Format: ``parsers/{parser_id}``.

        :returns: :class:`Parser`
        

    .. py:method:: get_parser_version(name: str) -> ParserVersion

        Returns one version of a parser, including its spec.

        :param name: str
          Resource name of the version. Format: ``parsers/{parser_id}/versions/{version}``, where
          ``{version}`` is either a version number or the alias ``latest``. ``latest`` is NOT_FOUND when every
          version of the parser has been deleted.

        :returns: :class:`ParserVersion`
        

    .. py:method:: get_rule(name: str) -> Rule

        Returns a single rule by its resource name.

        :param name: str
          Full resource name of the detection rule, in the form ``rules/{rule_id}``.

        :returns: :class:`Rule`
        

    .. py:method:: get_rule_config(name: str) -> RuleConfig

        Returns the detection-rule configuration for a catalog.

        :param name: str

        :returns: :class:`RuleConfig`
        

    .. py:method:: list_builtin_parser_versions(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[BuiltinParserVersion]

        Lists a built-in parser's published versions, oldest first (ascending 1..resource_revision), without
        their specs.

        :param parent: str
          Resource name of the built-in parser whose versions are listed. Format:
          ``builtin-parsers/{parser_id}``.
        :param page_size: int (optional)
          Maximum number of results to return in one page. If unset or 0, at most 100 versions are returned.
          The maximum allowed value is 1000.
        :param page_token: str (optional)
          Page token from a previous ``ListBuiltinParserVersions`` response, used to fetch the next page of
          results.

        :returns: Iterator over :class:`BuiltinParserVersion`
        

    .. py:method:: list_builtin_parsers( [, filter: Optional[str], page_size: Optional[int], page_token: Optional[str]]) -> Iterator[BuiltinParser]

        Lists the built-in parsers Databricks publishes, without their specs.

        :param filter: str (optional)
          AIP-160 filter expression. Built-ins are filterable by their ``tags``; the exact tag-filter grammar
          is defined by the server.
        :param page_size: int (optional)
          Maximum number of results to return in one page. This is a best-effort upper bound, not a guarantee:
          the server may return fewer items than requested (even zero) while more results still exist. If
          unset or 0, the server picks a default.
        :param page_token: str (optional)
          Page token from a previous ``ListBuiltinParsers`` response, used to fetch the next page of results.

        :returns: Iterator over :class:`BuiltinParser`
        

    .. py:method:: list_content_library_rules( [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[ContentLibraryRule]

        Lists Content Library rules. List omits ``template``; GetContentLibraryRule always returns it. Rules
        without valid identifiers are omitted.

        :param page_size: int (optional)
          Maximum number of rules to return. 0 uses the server default, and a value above 1000 is coerced to
          1000. The server may return fewer.
        :param page_token: str (optional)
          Page token from a previous ListContentLibraryRules response.

        :returns: Iterator over :class:`ContentLibraryRule`
        

    .. py:method:: list_datasources(catalog_name: str [, filter: Optional[str], page_size: Optional[int], page_token: Optional[str], schema_name: Optional[str], view: Optional[DatasourceView]]) -> Iterator[Datasource]

        Lists the datasources in a Unity Catalog catalog, optionally narrowed to one schema or filtered by
        name. Results are paginated. Datasources that are still being created or deleted are not listed.

        :param catalog_name: str
          Name of the Unity Catalog catalog to list datasources from. Required; each request lists the
          datasources of a single catalog.
        :param filter: str (optional)
          Filter expression that restricts the results to datasources with a given name, for example
          ``datasource_name = "my_source"``. Only a single exact-match comparison on ``datasource_name`` is
          supported, and it matches the datasource's current Unity Catalog name, which reads report in
          ``effective_datasource_name``. Filtered results are returned in a single page.
        :param page_size: int (optional)
          Maximum number of results to return in one page. This is a best-effort upper bound, not a guarantee:
          the server may return fewer items than requested (even zero) while more results still exist. If
          unset or 0, the server picks a default.
        :param page_token: str (optional)
        :param schema_name: str (optional)
          Name of a Unity Catalog schema in ``catalog_name``. Optional; if set, only the datasources in this
          schema are returned, and if omitted, the datasources in all schemas of the catalog are returned.
        :param view: :class:`DatasourceView` (optional)
          Which fields to return for each datasource. Defaults to ``DATASOURCE_VIEW_FULL``.
          ``DATASOURCE_VIEW_BASIC`` returns only the identity and Unity Catalog location fields.

        :returns: Iterator over :class:`Datasource`
        

    .. py:method:: list_parser_versions(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[ParserVersion]

        Lists a parser's versions, oldest first, without their specs.

        :param parent: str
          Resource name of the parser whose versions are listed. Format: ``parsers/{parser_id}``.
        :param page_size: int (optional)
          Maximum number of results to return in one page. This is a best-effort upper bound, not a guarantee:
          the server may return fewer items than requested (even zero) while more results still exist. If
          unset or 0, the server picks a default.
        :param page_token: str (optional)
          Page token from a previous ``ListParserVersions`` response, used to fetch the next page of results.
          Send the same ``parent`` when requesting later pages; a token from a request for a different parser
          is rejected.

        :returns: Iterator over :class:`ParserVersion`
        

    .. py:method:: list_parsers(catalog_name: str [, filter: Optional[str], page_size: Optional[int], page_token: Optional[str], schema_name: Optional[str]]) -> Iterator[Parser]

        Lists parsers in a catalog, without their specs.

        :param catalog_name: str
          Name of the parent UC catalog to list parsers from. Required: List is scoped to a single catalog,
          mirroring the Unity Catalog tables/functions APIs, which take catalog_name as a request field (bound
          to a query parameter) rather than a catalog path segment.
        :param filter: str (optional)
          AIP-160 filter expression. Parsers are filterable by ``parser_name``.
        :param page_size: int (optional)
          Maximum number of results to return in one page. This is a best-effort upper bound, not a guarantee:
          the server may return fewer items than requested (even zero) while more results still exist. If
          unset or 0, the server picks a default.
        :param page_token: str (optional)
          Page token from a previous ``ListParsers`` response, used to fetch the next page of results. Send
          the other request fields unchanged when requesting later pages; a token from a request with
          different fields is rejected.
        :param schema_name: str (optional)
          Name of the parent UC schema. Optional: when set, results are narrowed to this schema; when omitted,
          parsers across all schemas in ``catalog_name`` are returned.

        :returns: Iterator over :class:`Parser`
        

    .. py:method:: list_rules(catalog_name: str [, filter: Optional[str], page_size: Optional[int], page_token: Optional[str], schema_name: Optional[str], view: Optional[RuleView]]) -> Iterator[Rule]

        Lists rules, with optional filtering and pagination.

        :param catalog_name: str
          Name of the Unity Catalog catalog to list rules from. Required.
        :param filter: str (optional)
          Filter expression that restricts the results, such as ``rule_name = "my_rule"`` to return only the
          rule with that name. The name is matched against the current UC name, which reads report in
          ``effective_rule_name``.
        :param page_size: int (optional)
          Maximum number of rules to return. The server may return fewer. If unset or 0, the server picks a
          default page size.
        :param page_token: str (optional)
          Page token from a previous ``ListRules`` response, used to fetch the next page of results.
        :param schema_name: str (optional)
          Name of a Unity Catalog schema in ``catalog_name``. If set, only rules in this schema are returned.
          If unset, rules in all schemas of the catalog are returned.
        :param view: :class:`RuleView` (optional)
          How much of each rule to return. Defaults to ``RULE_VIEW_FULL``. ``RULE_VIEW_BASIC`` returns only
          each rule's identity and Unity Catalog location.

        :returns: Iterator over :class:`Rule`
        

    .. py:method:: update_alert_config(name: str, alert_config: AlertConfig, update_mask: FieldMask [, etag: Optional[str]]) -> AlertConfig

        Updates the alert delivery configuration for a catalog.

        :param name: str
        :param alert_config: :class:`AlertConfig`
        :param update_mask: FieldMask
          The field mask must be a single string, with multiple fields separated by commas (no spaces). The
          field path is relative to the resource object, using a dot (``.``) to navigate sub-fields (e.g.,
          ``author.given_name``). Specification of elements in sequence or map fields is not allowed, as only
          the entire collection field can be specified. Field names must exactly match the resource field
          names.

          A field mask of ``*`` indicates full replacement. It’s recommended to always explicitly list the
          fields being updated and avoid using ``*`` wildcards, as it can lead to unintended results if the
          API changes in the future.
        :param etag: str (optional)
          Optimistic-concurrency precondition: if set and it does not match the resource's current ``etag``,
          the update is rejected as a conflict (HTTP 409).

        :returns: :class:`AlertConfig`
        

    .. py:method:: update_common_config(name: str, common_config: CommonConfig, update_mask: FieldMask [, etag: Optional[str]]) -> CommonConfig

        Updates the common Lakewatch configuration for a catalog.

        :param name: str
        :param common_config: :class:`CommonConfig`
        :param update_mask: FieldMask
          The field mask must be a single string, with multiple fields separated by commas (no spaces). The
          field path is relative to the resource object, using a dot (``.``) to navigate sub-fields (e.g.,
          ``author.given_name``). Specification of elements in sequence or map fields is not allowed, as only
          the entire collection field can be specified. Field names must exactly match the resource field
          names.

          A field mask of ``*`` indicates full replacement. It’s recommended to always explicitly list the
          fields being updated and avoid using ``*`` wildcards, as it can lead to unintended results if the
          API changes in the future.
        :param etag: str (optional)
          Optimistic-concurrency precondition: if set and it does not match the resource's current ``etag``,
          the update is rejected as a conflict (HTTP 409).

        :returns: :class:`CommonConfig`
        

    .. py:method:: update_datasource(name: str, datasource: Datasource, update_mask: FieldMask [, etag: Optional[str]]) -> Datasource

        Updates an existing datasource.

        :param name: str
          Resource name of the datasource, in the format ``datasources/{datasource_id}``. Unlike the
          datasource's Unity Catalog location (``catalog_name``, ``schema_name``, and ``datasource_name``),
          the name does not change when the datasource or its catalog or schema is renamed in Unity Catalog.
        :param datasource: :class:`Datasource`
        :param update_mask: FieldMask
          The field mask must be a single string, with multiple fields separated by commas (no spaces). The
          field path is relative to the resource object, using a dot (``.``) to navigate sub-fields (e.g.,
          ``author.given_name``). Specification of elements in sequence or map fields is not allowed, as only
          the entire collection field can be specified. Field names must exactly match the resource field
          names.

          A field mask of ``*`` indicates full replacement. It’s recommended to always explicitly list the
          fields being updated and avoid using ``*`` wildcards, as it can lead to unintended results if the
          API changes in the future.
        :param etag: str (optional)
          Optimistic-concurrency precondition: if set to a non-empty value that does not match the resource's
          current ``etag``, the update is rejected as a conflict (HTTP 409). Omit this field or send an empty
          string to update unconditionally.

        :returns: :class:`Datasource`
        

    .. py:method:: update_datasource_config(name: str, datasource_config: DatasourceConfig, update_mask: FieldMask [, etag: Optional[str]]) -> DatasourceConfig

        Updates the datasource ingestion configuration for a catalog.

        :param name: str
        :param datasource_config: :class:`DatasourceConfig`
        :param update_mask: FieldMask
          The field mask must be a single string, with multiple fields separated by commas (no spaces). The
          field path is relative to the resource object, using a dot (``.``) to navigate sub-fields (e.g.,
          ``author.given_name``). Specification of elements in sequence or map fields is not allowed, as only
          the entire collection field can be specified. Field names must exactly match the resource field
          names.

          A field mask of ``*`` indicates full replacement. It’s recommended to always explicitly list the
          fields being updated and avoid using ``*`` wildcards, as it can lead to unintended results if the
          API changes in the future.
        :param etag: str (optional)
          Optimistic-concurrency precondition: if set and it does not match the resource's current ``etag``,
          the update is rejected as a conflict (HTTP 409).

        :returns: :class:`DatasourceConfig`
        

    .. py:method:: update_rule(name: str, rule: Rule, update_mask: FieldMask [, etag: Optional[str]]) -> Rule

        Updates an existing rule.

        :param name: str
          Resource name, in the form ``rules/{rule_id}``. Assigned by the server on create; required on
          update.
        :param rule: :class:`Rule`
          The rule with its new field values. ``rule.name`` identifies the rule to update.
        :param update_mask: FieldMask
          The set of fields to update. Only fields named in the mask are modified.
        :param etag: str (optional)
          Optimistic-concurrency token from the latest read. A non-empty token that does not match the current
          ``etag`` rejects the update as a conflict (HTTP 409). Omit this field or provide an empty string to
          update unconditionally.

        :returns: :class:`Rule`
        

    .. py:method:: update_rule_config(name: str, rule_config: RuleConfig, update_mask: FieldMask [, etag: Optional[str]]) -> RuleConfig

        Updates the detection-rule configuration for a catalog.

        :param name: str
        :param rule_config: :class:`RuleConfig`
        :param update_mask: FieldMask
          The field mask must be a single string, with multiple fields separated by commas (no spaces). The
          field path is relative to the resource object, using a dot (``.``) to navigate sub-fields (e.g.,
          ``author.given_name``). Specification of elements in sequence or map fields is not allowed, as only
          the entire collection field can be specified. Field names must exactly match the resource field
          names.

          A field mask of ``*`` indicates full replacement. It’s recommended to always explicitly list the
          fields being updated and avoid using ``*`` wildcards, as it can lead to unintended results if the
          API changes in the future.
        :param etag: str (optional)
          Optimistic-concurrency precondition: if set and it does not match the resource's current ``etag``,
          the update is rejected as a conflict (HTTP 409).

        :returns: :class:`RuleConfig`
        