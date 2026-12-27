``w.service_principal_secrets_proxy``: Service Principal Secrets Proxy
======================================================================
.. currentmodule:: databricks.sdk.service.oauth2

.. py:class:: ServicePrincipalSecretsProxyAPI

    These APIs enable administrators to manage service principal secrets at the workspace level. To use these
    APIs, the service principal must be first added to the current workspace.

    You can use the generated secrets to obtain OAuth access tokens for a service principal, which can then be
    used to access Databricks Accounts and Workspace APIs. For more information, see `Authentication using
    OAuth tokens for service principals <https://docs.databricks.com/dev-tools/authentication-oauth.html>`__.

    In addition, the generated secrets can be used to configure the Databricks Terraform Providerto
    authenticate with the service principal. For more information, see `Databricks Terraform Provider
    <https://github.com/databricks/terraform-provider-databricks/blob/master/docs/index.md#authenticating-with-service-principal>`__.

    .. py:method:: create(service_principal_id: str [, lifetime: Optional[str], scopes: Optional[List[str]]]) -> CreateServicePrincipalSecretResponse

        Create a secret for the given service principal.

        :param service_principal_id: str
          The service principal ID.
        :param lifetime: str (optional)
          The lifetime of the secret in seconds. If this parameter is not provided, the secret will have a
          default lifetime of 730 days (63072000s).
        :param scopes: List[str] (optional)
          OAuth API scopes to bind to the secret; a minted token cannot exceed them. Empty = unrestricted
          (all-apis). E.g. all-apis, sql, iam.groups:read.

        :returns: :class:`CreateServicePrincipalSecretResponse`
        

    .. py:method:: delete(service_principal_id: str, secret_id: str)

        Delete a secret from the given service principal.

        :param service_principal_id: str
          The service principal ID.
        :param secret_id: str
          The secret ID.


        

    .. py:method:: list(service_principal_id: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[SecretInfo]

        List all secrets associated with the given service principal. This operation only returns information
        about the secrets themselves and does not include the secret values. On the account endpoint, pass
        ``-`` as the service principal to list the secrets of every service principal in the account (account
        admins only). On the workspace endpoint, pass ``-`` to list the secrets of the service principals the
        caller may list (where enabled).

        :param service_principal_id: str
          The service principal ID. On the account endpoint, ``-`` lists the secrets of every service
          principal in the account; that form is account-admin only and returns each secret with
          service_principal_id set to its owner. On the workspace endpoint, ``-`` lists the secrets of the
          service principals in the workspace that the caller may list secrets for, one page at a time, and
          also sets service_principal_id on each secret. The caller must be a user, not the system. Where the
          workspace listing is not enabled, the workspace endpoint rejects ``-``. The workspace form of ``-``
          is in development; the per-principal form is GA.
        :param page_size: int (optional)
          The maximum number of entries in one page of an account-wide (``-``) listing. On the account
          endpoint, it counts secrets: omitted or zero selects the default of 100, and values above 1000 are
          reduced to 1000. On the workspace endpoint, it counts service principals scanned: omitted or zero
          selects the default of 25, and values above 100 are reduced to 100. A negative value is rejected
          with INVALID_PARAMETER_VALUE on both endpoints. A page may hold fewer secrets than this, even none,
          while more pages remain. A single service principal's listing ignores it.
        :param page_token: str (optional)
          An opaque page token which was the ``next_page_token`` in the response of the previous request to
          list the secrets for this service principal. Provide this token to retrieve the next page of secret
          entries. When providing a ``page_token``, all other parameters provided to the request must match
          the previous request. To list all of the secrets for a service principal, it is necessary to
          continue requesting pages of entries until the response contains no ``next_page_token``. Note that
          the number of entries returned must not be used to determine when the listing is complete.
          Pagination applies only when ``service_principal`` is ``-``. A request for a single service
          principal rejects a page token. On the workspace endpoint, a page may hold no secrets while
          ``next_page_token`` is set, because the page scans service principals and a principal the caller may
          not list contributes nothing.

        :returns: Iterator over :class:`SecretInfo`
        