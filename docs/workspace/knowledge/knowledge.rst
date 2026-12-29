``w.knowledge``: Knowledge.v1
=============================
.. currentmodule:: databricks.sdk.service.knowledge

.. py:class:: KnowledgeAPI

    Create and manage knowledge pages — business terms and concepts organized by domain and linked to
    tables, dashboards, notebooks, and other assets so users can discover trusted, governed definitions.

    .. py:method:: create_asset_link(parent: str, asset_link: AssetLink) -> AssetLink

        Create an asset link on a page. For REST, send AssetLink fields directly as the JSON request body; the
        parent path supplies the page and category. An existing target with the same asset type, scope, and
        resolved asset ID in that page/category returns the original link and creation time.

        :param parent: str
          Category collection on the page in which to create the link. Format:
          ``pages/{page_id}/asset-link-categories/{category}``, where ``{category}`` is a ``LinkCategory``
          value (``SOURCE`` or ``RELATED_ASSETS``).
        :param asset_link: :class:`AssetLink`
          The link to create. ``asset_type``, ``asset_scope_id``, and ``asset_id`` are required. The server
          assigns ``name`` and ``create_time``; the path supplies the page and category. A duplicate target in
          that category returns the existing link.

        :returns: :class:`AssetLink`
        

    .. py:method:: create_page(page: Page [, request_id: Optional[str]]) -> Page

        Create a knowledge page. Optional ``request_id`` makes retries idempotent while the page exists;
        without it, retries can create duplicate drafts. For REST, send Page fields as the JSON body and
        ``request_id`` as a query parameter. When page permissions are enforced, creating a published page or
        assigning another owner requires Page Manager or Domain Admin permissions on the domain, including
        inherited grants. Creating your own draft requires neither grant.

        Errors: ``INVALID_PARAMETER_VALUE`` (missing ``page``/``domain`` or field validation), ``NOT_FOUND``
        (the referenced ``domain`` does not exist), ``ALREADY_EXISTS`` (a published page with the same
        ``domain`` and ``display_name`` already exists), ``PERMISSION_DENIED`` (insufficient permissions),
        ``RESOURCE_EXHAUSTED`` (rate limited), ``INTERNAL_ERROR`` (unexpected failure).

        :param page: :class:`Page`
          The page to create. ``domain`` and ``display_name`` are required; the server assigns ``name``,
          ``create_time``, and ``update_time``. Other fields follow the defaults and format requirements
          documented on Page.
        :param request_id: str (optional)
          Optional UUIDv4 scoped to the account and caller. Retries return the current page without applying
          retry payload changes. Every retry must pass request validation and current create permissions, plus
          view permission on the returned page. Deletion releases the token; later retries may create a new
          page.

        :returns: :class:`Page`
        

    .. py:method:: delete_asset_link(name: str)

        Delete an asset link by its full resource name. Returns NOT_FOUND if the link does not exist,
        including when it has already been deleted.

        :param name: str
          Resource name of the link to delete. Format:
          ``pages/{page_id}/asset-link-categories/{category}/asset-links/{link_id}``


        

    .. py:method:: delete_page(name: str)

        Delete a knowledge page by resource name.

        Returns ``NOT_FOUND`` if no page with the given ``name`` exists.

        :param name: str
          Resource name of the page to delete. Format: ``pages/{page_id}``


        

    .. py:method:: get_asset_link(name: str) -> AssetLink

        Get an asset link by its full resource name. Table links return the table's current FQN and require
        access to that table. Query and Genie links return native UUIDs and require access in the caller's
        workspace. Returns NOT_FOUND if the link is missing or its target identifier cannot be resolved.

        :param name: str
          Resource name of the link to retrieve. Format:
          ``pages/{page_id}/asset-link-categories/{category}/asset-links/{link_id}``

        :returns: :class:`AssetLink`
        

    .. py:method:: get_page(name: str) -> Page

        Get a knowledge page by resource name.

        Returns ``NOT_FOUND`` if no page with the given ``name`` exists.

        :param name: str
          Resource name of the page to retrieve. Format: ``pages/{page_id}``

        :returns: :class:`Page`
        

    .. py:method:: list_pages( [, filter: Optional[str], page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Page]

        List visible knowledge pages in the account, optionally narrowed by ``domain`` and ``state``. With a
        domain filter, the caller must administer that domain, including through inherited grants. Without a
        domain filter, including when filtering only by state, account-wide Manage Discover or Account Admin
        permission is required. List returns page metadata.

        :param filter: str (optional)
          Filter clauses with double-quoted values, joined by uppercase ``AND``. Each field may appear once:

          - ``domain = "domains/{domain_id}"`` includes that domain and its subdomains.
          - ``state = "DRAFT"`` or ``state = "PUBLISHED"`` matches that state exactly. For example: ``domain =
            "domains/{domain_id}" AND state = "PUBLISHED"``. Other fields and operators are not supported. An
            omitted or blank filter lists visible pages across the account, subject to ListPages permissions.
        :param page_size: int (optional)
          Maximum number of pages to return, from 1 to 100. Defaults to 50 when omitted. The server may return
          fewer.
        :param page_token: str (optional)
          Opaque ``next_page_token`` from a previous ListPages response. Omit on the first request; pass it
          unchanged and keep the same filter when continuing.

        :returns: Iterator over :class:`Page`
        

    .. py:method:: update_page(name: str, page: Page, update_mask: FieldMask) -> Page

        Update an existing knowledge page. For REST, send Page fields directly as the JSON body and supply
        ``update_mask`` as a query parameter. The resource ``name`` identifies the page; omitted mask fields
        retain their stored values.

        Errors: ``INVALID_PARAMETER_VALUE`` (field validation or a nonexistent target domain), ``NOT_FOUND``
        (the page does not exist), ``ALREADY_EXISTS`` (a rename or domain change would collide with another
        published page), ``PERMISSION_DENIED`` (insufficient permissions), ``RESOURCE_EXHAUSTED``,
        ``ABORTED``, ``INTERNAL_ERROR``.

        :param name: str
          Resource name in the form ``pages/{page_id}``, where ``page_id`` is a server-generated UUID. Omit on
          create; required to identify the page on update. Get and Delete also address pages by this full
          resource name.
        :param page: :class:`Page`
          The page to update. ``name`` is required in the form ``pages/{page_id}``. Only fields selected by
          ``update_mask`` are written.
        :param update_mask: FieldMask
          Nonempty set of Page fields to update. Supported paths are ``domain``, ``display_name``, ``body``,
          ``synonyms``, ``description``, ``state``, and ``owner_ids``, without a ``page.`` prefix. Wildcards
          and server-assigned fields are not supported. In REST requests, pass a comma-separated query
          parameter, for example ``update_mask=display_name,body``. There is no implicit update of all fields.

        :returns: :class:`Page`
        