``w.resource_quotas``: Resource Quotas
======================================
.. currentmodule:: databricks.sdk.service.catalog

.. py:class:: ResourceQuotasAPI

    Unity Catalog enforces resource quotas on all securable objects, which limits the number of resources that
    can be created. Quotas are expressed in terms of a resource type and a parent (for example, tables per
    metastore or schemas per catalog). The resource quota APIs enable you to monitor your current usage and
    limits. For more information on resource quotas see the `Unity Catalog documentation
    <https://docs.databricks.com/aws/en/resources/manage-resource-quotas>`__.

    .. py:method:: get_quota(parent_securable_type: str, parent_full_name: str, quota_name: str) -> GetQuotaResponse

        The GetQuota API returns usage information for a single resource quota, defined as a child-parent
        pair. This API also refreshes the quota count if it is out of date. Refreshes are triggered
        asynchronously. The updated count might not be returned in the first call.

        :param parent_securable_type: str
          Securable type of the quota parent, in lowercase, such as schema or metastore.
        :param parent_full_name: str
          Full name of the parent resource. Provide the metastore ID if the parent is a metastore.
        :param quota_name: str
          Name of the quota: the lowercase securable type followed by "-quota", such as table-quota or
          schema-quota.

        :returns: :class:`GetQuotaResponse`
        

    .. py:method:: list_quotas( [, max_results: Optional[int], page_token: Optional[str]]) -> Iterator[QuotaInfo]

        ListQuotas returns all quota values under the metastore. There are no SLAs on the freshness of the
        counts returned. This API does not trigger a refresh of quota counts.

        PAGINATION BEHAVIOR: The API is by default paginated, a page may contain zero results while still
        providing a next_page_token. Clients must continue reading pages until next_page_token is absent,
        which is the only indication that the end of results has been reached.

        :param max_results: int (optional)
          The maximum number of quotas to return in one page. Defaults to 100 when not set, and the server
          caps the page size at 500.
        :param page_token: str (optional)
          Opaque token for the next page of results.

        :returns: Iterator over :class:`QuotaInfo`
        