``w.providers``: Providers
==========================
.. currentmodule:: databricks.sdk.service.sharing

.. py:class:: ProvidersAPI

    A data provider is an object representing the organization in the real world who shares the data. A
    provider contains shares which further contain the shared data.

    .. py:method:: create(name: str, authentication_type: AuthenticationType [, comment: Optional[str], recipient_profile_str: Optional[str]]) -> ProviderInfo


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            public_share_recipient = """{
                    "shareCredentialsVersion":1,
                    "bearerToken":"dapiabcdefghijklmonpqrstuvwxyz",
                    "endpoint":"https://sharing.delta.io/delta-sharing/"
                }
            """
            
            created = w.providers.create(name=f"sdk-{time.time_ns()}", recipient_profile_str=public_share_recipient)
            
            # cleanup
            w.providers.delete(name=created.name)

        Creates a new authentication provider minimally based on a name and authentication type. The caller
        must be an admin on the metastore.

        :param name: str
          The name of the Provider.
        :param authentication_type: :class:`AuthenticationType`
        :param comment: str (optional)
          Description about the provider.
        :param recipient_profile_str: str (optional)
          This field is required when the **authentication_type** is **TOKEN**, **OAUTH_CLIENT_CREDENTIALS**
          or not provided.

        :returns: :class:`ProviderInfo`
        

    .. py:method:: delete(name: str)

        Deletes an authentication provider, if the caller is a metastore admin or is the owner of the
        provider.

        :param name: str
          Name of the provider.


        

    .. py:method:: get(name: str) -> ProviderInfo


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            public_share_recipient = """{
                    "shareCredentialsVersion":1,
                    "bearerToken":"dapiabcdefghijklmonpqrstuvwxyz",
                    "endpoint":"https://sharing.delta.io/delta-sharing/"
                }
            """
            
            created = w.providers.create(name=f"sdk-{time.time_ns()}", recipient_profile_str=public_share_recipient)
            
            _ = w.providers.get(name=created.name)
            
            # cleanup
            w.providers.delete(name=created.name)

        Gets a specific authentication provider. The caller must supply the name of the provider, and must
        either be a metastore admin or the owner of the provider.

        :param name: str
          Name of the provider.

        :returns: :class:`ProviderInfo`
        

    .. py:method:: list( [, data_provider_global_metastore_id: Optional[str], max_results: Optional[int], page_token: Optional[str]]) -> Iterator[ProviderInfo]


        Usage:

        .. code-block::

            from databricks.sdk import WorkspaceClient
            from databricks.sdk.service import sharing
            
            w = WorkspaceClient()
            
            all = w.providers.list(sharing.ListProvidersRequest())

        Gets an array of available authentication providers. The caller must either be a metastore admin, have
        the **USE_PROVIDER** privilege on the providers, or be the owner of the providers. Providers not owned
        by the caller and for which the caller does not have the **USE_PROVIDER** privilege are not included
        in the response. There is no guarantee of a specific ordering of the elements in the array.

        :param data_provider_global_metastore_id: str (optional)
          If not provided, all providers will be returned. If no providers exist with this ID, no results will
          be returned.
        :param max_results: int (optional)
          Maximum number of providers to return.

          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to a value less than 0, an invalid parameter error is returned;
          - If not set, all valid providers are returned (not recommended).
          - Note: The number of returned providers might be less than the specified max_results size, even
            zero. The only definitive indication that no further providers can be fetched is when the
            next_page_token is unset from the response.
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`ProviderInfo`
        

    .. py:method:: list_provider_share_asset_global_distribution_statuses(provider_name: str, share_name: str [, page_size: Optional[int], page_token: Optional[str]]) -> ListProviderShareAssetGlobalDistributionStatusesResponse

        Lists the global distribution status of every table and view in a share the caller receives, as copied
        to the caller's metastore region. Requires the same privileges as GetProvider.

        :param provider_name: str
          Name of the provider that shares the share.
        :param share_name: str
          Name of the share.
        :param page_size: int (optional)
          Maximum number of statuses to return, at most 100. If unset or 0, the server uses 100.
        :param page_token: str (optional)
          Token from a previous response's next_page_token, used to fetch the next page.

        :returns: :class:`ListProviderShareAssetGlobalDistributionStatusesResponse`
        

    .. py:method:: list_provider_share_assets(provider_name: str, share_name: str [, function_max_results: Optional[int], notebook_max_results: Optional[int], skill_max_results: Optional[int], table_max_results: Optional[int], volume_max_results: Optional[int]]) -> ListProviderShareAssetsResponse

        Get arrays of assets associated with a specified provider's share. The caller is the recipient of the
        share.

        :param provider_name: str
          The name of the provider who owns the share.
        :param share_name: str
          The name of the share.
        :param function_max_results: int (optional)
          Maximum number of functions to return.
        :param notebook_max_results: int (optional)
          Maximum number of notebooks to return.
        :param skill_max_results: int (optional)
          Maximum number of skills to return.
        :param table_max_results: int (optional)
          Maximum number of tables to return.
        :param volume_max_results: int (optional)
          Maximum number of volumes to return.

        :returns: :class:`ListProviderShareAssetsResponse`
        

    .. py:method:: list_shares(name: str [, max_results: Optional[int], page_token: Optional[str]]) -> Iterator[ProviderShare]


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            public_share_recipient = """{
                    "shareCredentialsVersion":1,
                    "bearerToken":"dapiabcdefghijklmonpqrstuvwxyz",
                    "endpoint":"https://sharing.delta.io/delta-sharing/"
                }
            """
            
            created = w.providers.create(name=f"sdk-{time.time_ns()}", recipient_profile_str=public_share_recipient)
            
            shares = w.providers.list_shares(name=created.name)
            
            # cleanup
            w.providers.delete(name=created.name)

        Gets an array of a specified provider's shares within the metastore where:

        - the caller is a metastore admin, or
        - the caller is the owner.

        :param name: str
          Name of the provider in which to list shares.
        :param max_results: int (optional)
          Maximum number of shares to return.

          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to a value less than 0, an invalid parameter error is returned;
          - If not set, all valid shares are returned (not recommended).
          - Note: The number of returned shares might be less than the specified max_results size, even zero.
            The only definitive indication that no further shares can be fetched is when the next_page_token
            is unset from the response.
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`ProviderShare`
        

    .. py:method:: update(name: str [, comment: Optional[str], new_name: Optional[str], owner: Optional[str], recipient_profile_str: Optional[str]]) -> ProviderInfo


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            public_share_recipient = """{
                    "shareCredentialsVersion":1,
                    "bearerToken":"dapiabcdefghijklmonpqrstuvwxyz",
                    "endpoint":"https://sharing.delta.io/delta-sharing/"
                }
            """
            
            created = w.providers.create(name=f"sdk-{time.time_ns()}", recipient_profile_str=public_share_recipient)
            
            _ = w.providers.update(name=created.name, comment="Comment for update")
            
            # cleanup
            w.providers.delete(name=created.name)

        Updates the information for an authentication provider, if the caller is a metastore admin or is the
        owner of the provider. If the update changes the provider name, the caller must be both a metastore
        admin and the owner of the provider.

        :param name: str
          Name of the provider.
        :param comment: str (optional)
          Description about the provider.
        :param new_name: str (optional)
          New name for the provider.
        :param owner: str (optional)
          Username of Provider owner.
        :param recipient_profile_str: str (optional)
          This field is required when the **authentication_type** is **TOKEN**, **OAUTH_CLIENT_CREDENTIALS**
          or not provided.

        :returns: :class:`ProviderInfo`
        