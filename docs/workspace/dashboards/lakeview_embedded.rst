``w.lakeview_embedded``: Lakeview Embedded
==========================================
.. currentmodule:: databricks.sdk.service.dashboards

.. py:class:: LakeviewEmbeddedAPI

    Token-based Lakeview APIs for embedding dashboards in external applications.

    .. py:method:: get_published_dashboard_token_info(dashboard_id: str [, external_value: Optional[str], external_viewer_id: Optional[str], serving_endpoint_ids: Optional[List[str]]]) -> GetPublishedDashboardTokenInfoResponse

        Get the OAuth scope and authorization details needed to mint a token that is scoped to viewing the
        published dashboard, for example to embed it in an external application. Pass the response fields,
        with ``authorization_details`` serialized as a JSON string, to the workspace OAuth token endpoint with
        the ``client_credentials`` grant to mint the token. See `Embedding for external users
        <https://docs.databricks.com/dashboards/share/embedding/external-embed>`__.

        The caller must be a workspace user with one of the following entitlements: Workspace access,
        Databricks SQL access, or Consumer access.

        Account-level users who are not members of the workspace cannot call this endpoint, even if the
        dashboard has been shared with them.

        :param dashboard_id: str
          UUID identifying the published dashboard.
        :param external_value: str (optional)
          Value to carry in the token for this viewer, such as a tenant or region key. Dashboard dataset
          queries can reference it as ``__aibi_external_value`` to filter data per viewer. The combined size
          of ``external_value`` and ``external_viewer_id`` must be less than 1 KB.
        :param external_viewer_id: str (optional)
          Identifier of the viewer in the external application. It is recorded in dashboard audit logs, so it
          should be unique per viewer and must not contain personally identifiable information.
        :param serving_endpoint_ids: List[str] (optional)
          IDs of the serving endpoints that the dashboard's datasets query, such as through ``ai_query``. For
          each ID, the response's ``authorization_details`` include a grant that lets the minted token query
          that endpoint. Only dashboards published with individual data permissions need this field.
          Dashboards published with shared data permissions query endpoints with the publisher's credentials,
          so omit this field for those dashboards.

          Each ID is the 32-character ``id`` field returned by ``GET /api/2.0/serving-endpoints/{name}``.
          Foundation Model API endpoints don't have an ID and don't need to be listed. Repeat the query
          parameter once per ID. Duplicate IDs count once, and at most 10 distinct IDs are allowed.

          The service principal that mints the token must have ``CAN_QUERY`` on every listed endpoint, or the
          OAuth token request fails. Set this field from your server's configuration, not from viewer input.

        :returns: :class:`GetPublishedDashboardTokenInfoResponse`
        