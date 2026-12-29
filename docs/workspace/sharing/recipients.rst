``w.recipients``: Recipients
============================
.. currentmodule:: databricks.sdk.service.sharing

.. py:class:: RecipientsAPI

    A recipient is an object you create using :method:recipients/create to represent an organization which you
    want to allow access shares. The way how sharing works differs depending on whether or not your recipient
    has access to a Databricks workspace that is enabled for Unity Catalog:

    - For recipients with access to a Databricks workspace that is enabled for Unity Catalog, you can create a
      recipient object along with a unique sharing identifier you get from the recipient. The sharing
      identifier is the key identifier that enables the secure connection. This sharing mode is called
      **Databricks-to-Databricks sharing**.
    - For recipients without access to a Databricks workspace that is enabled for Unity Catalog, when you
      create a recipient object, Databricks generates an activation link you can send to the recipient. The
      recipient follows the activation link to download the credential file, and then uses the credential file
      to establish a secure connection to receive the shared data. This sharing mode is called **open
      sharing**.

    .. py:method:: create(name: str, authentication_type: AuthenticationType [, allowed_acceptance_types: Optional[List[AuthenticationType]], allowed_data_recipient_global_metastore_ids: Optional[List[str]], comment: Optional[str], data_recipient_global_metastore_id: Optional[str], email: Optional[str], expiration_time: Optional[int], id: Optional[str], ip_access_list: Optional[IpAccessList], owner: Optional[str], properties_kvpairs: Optional[SecurablePropertiesKvPairs], secure_connect_enablement: Optional[SecureConnectEnablementEnum], sharing_code: Optional[str]]) -> RecipientInfo


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            created = w.recipients.create(name=f"sdk-{time.time_ns()}")
            
            # cleanup
            w.recipients.delete(name=created.name)

        Creates a new recipient with the delta sharing authentication type in the metastore. The caller must
        be a metastore admin or have the **CREATE_RECIPIENT** privilege on the metastore.

        :param name: str
          Name of Recipient.
        :param authentication_type: :class:`AuthenticationType`
          Authentication type that the recipient uses to access shared data. The type is set when the
          recipient is created and cannot be changed afterwards.
        :param allowed_acceptance_types: List[:class:`AuthenticationType`] (optional)
          Authentication types the invitee may choose from when activating. Each value must be **TOKEN** or
          **DATABRICKS**. Empty allows both. This field is only present when the **authentication_type** is
          **EMAIL**.
        :param allowed_data_recipient_global_metastore_ids: List[str] (optional)
          Optional allowlist of the data recipient's global metastore IDs permitted to accept the invite with
          the DATABRICKS acceptance type. Each ID is of the form **cloud**:**region**:**metastore-uuid**.
          Empty means any metastore is allowed. It has no effect when **allowed_acceptance_types** doesn't
          allow **DATABRICKS**. This field is only present when the **authentication_type** is **EMAIL**.
        :param comment: str (optional)
          Description about the recipient.
        :param data_recipient_global_metastore_id: str (optional)
          The global Unity Catalog metastore id provided by the data recipient. This field is only present
          when the **authentication_type** is **DATABRICKS**. The identifier is of format
          **cloud**:**region**:**metastore-uuid**.
        :param email: str (optional)
          The invited email address. Required when the **authentication_type** is **EMAIL**, and only present
          for those recipients.
        :param expiration_time: int (optional)
          Expiration timestamp of the token, in epoch milliseconds.
        :param id: str (optional)
          Unique identifier of the recipient.
        :param ip_access_list: :class:`IpAccessList` (optional)
          IP addresses from which a recipient with the **TOKEN** or **OIDC_FEDERATION** authentication type
          can access shared data. For a **TOKEN** recipient, the list also restricts where the token can be
          activated. Access is allowed from any IP address when the list is not set. On update, the provided
          list replaces the existing one, and an empty list removes the restriction. The list cannot be set
          when the **authentication_type** is **DATABRICKS**.
        :param owner: str (optional)
          Username of the recipient owner. When omitted on create, the caller becomes the owner.
        :param properties_kvpairs: :class:`SecurablePropertiesKvPairs` (optional)
          Recipient properties as map of string key-value pairs. When provided in update request, the
          specified properties will override the existing properties. To add and remove properties, one would
          need to perform a read-modify-write.
        :param secure_connect_enablement: :class:`SecureConnectEnablementEnum` (optional)
          The recipient-level SecureConnect setting. Share-level settings can override it. If unset at
          creation and the metastore's ``delta_sharing_secure_connect_enablement`` is
          ``NEW_RECIPIENTS_ENABLED``, it is set to ``ENABLED``; otherwise it stays unset, which means
          disabled. Clean room recipients are created without it and follow the metastore's
          ``clean_room_secure_connect_enablement``; setting ``ENABLED`` later opts a clean room recipient in,
          but ``DISABLED`` does not opt it out. Has no effect, and is returned unset, for accounts where this
          setting is not supported.
        :param sharing_code: str (optional)
          The one-time sharing code provided by the data recipient. This field is only present when the
          **authentication_type** is **DATABRICKS**.

        :returns: :class:`RecipientInfo`
        

    .. py:method:: delete(name: str)

        Deletes the specified recipient from the metastore. The caller must be the owner of the recipient.

        :param name: str
          Name of the recipient.


        

    .. py:method:: get(name: str) -> RecipientInfo


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            created = w.recipients.create(name=f"sdk-{time.time_ns()}")
            
            _ = w.recipients.get(name=created.name)
            
            # cleanup
            w.recipients.delete(name=created.name)

        Gets a share recipient from the metastore. The caller must be one of:

        - A user with **USE_RECIPIENT** privilege on the metastore
        - The owner of the share recipient
        - A metastore admin

        :param name: str
          Name of the recipient.

        :returns: :class:`RecipientInfo`
        

    .. py:method:: list( [, data_recipient_global_metastore_id: Optional[str], max_results: Optional[int], page_token: Optional[str], parent_recipient_name: Optional[str]]) -> Iterator[RecipientInfo]


        Usage:

        .. code-block::

            from databricks.sdk import WorkspaceClient
            from databricks.sdk.service import sharing
            
            w = WorkspaceClient()
            
            all = w.recipients.list(sharing.ListRecipientsRequest())

        Gets an array of all share recipients within the current metastore where:

        - the caller is a metastore admin, or
        - the caller is the owner. There is no guarantee of a specific ordering of the elements in the array.

        :param data_recipient_global_metastore_id: str (optional)
          Global Unity Catalog metastore ID of a **DATABRICKS** recipient to filter by. If not provided, all
          recipients will be returned. If no recipients exist with this ID, no results will be returned.
        :param max_results: int (optional)
          Maximum number of recipients to return.

          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to a value less than 0, an invalid parameter error is returned;
          - If not set, all valid recipients are returned (not recommended).
          - Note: The number of returned recipients might be less than the specified max_results size, even
            zero. The only definitive indication that no further recipients can be fetched is when the
            next_page_token is unset from the response.
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.
        :param parent_recipient_name: str (optional)
          If set, the response is scoped to the child recipients of the named parent recipient. Child
          recipients are otherwise hidden from the default list response. Only applicable to email recipient
          parents — non-email recipients have no children to scope to.

        :returns: Iterator over :class:`RecipientInfo`
        

    .. py:method:: rotate_token(name: str, existing_token_expire_in_seconds: int) -> RecipientInfo


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            created = w.recipients.create(name=f"sdk-{time.time_ns()}")
            
            recipient_info = w.recipients.rotate_token(name=created.name, existing_token_expire_in_seconds=0)
            
            # cleanup
            w.recipients.delete(name=created.name)

        Refreshes the specified recipient's delta sharing authentication token with the provided token info.
        The caller must be the owner of the recipient. Rotation issues a new token with a new activation URL
        and is only supported for recipients with the **TOKEN** authentication type. Rotation fails with
        **INVALID_PARAMETER_VALUE** when the recipient already has two activated tokens.

        :param name: str
          The name of the Recipient.
        :param existing_token_expire_in_seconds: int
          Number of seconds from now after which the existing bearer token expires. The rotation can only move
          the expiration_time of the existing token earlier, and a value that would extend it returns an
          error. Use 0 to expire the existing token immediately. A negative number returns an error.

        :returns: :class:`RecipientInfo`
        

    .. py:method:: share_permissions(name: str [, max_results: Optional[int], page_token: Optional[str]]) -> GetRecipientSharePermissionsResponse


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            created = w.recipients.create(name=f"sdk-{time.time_ns()}")
            
            share_permissions = w.recipients.share_permissions(name=created.name)
            
            # cleanup
            w.recipients.delete(name=created.name)

        Gets the share permissions for the specified Recipient. The caller must have the **USE_RECIPIENT**
        privilege on the metastore or be the owner of the Recipient.

        :param name: str
          The name of the Recipient.
        :param max_results: int (optional)
          Maximum number of permissions to return.

          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to a value less than 0, an invalid parameter error is returned;
          - If not set, all valid permissions are returned (not recommended).
          - Note: The number of returned permissions might be less than the specified max_results size, even
            zero. The only definitive indication that no further permissions can be fetched is when the
            next_page_token is unset from the response.
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: :class:`GetRecipientSharePermissionsResponse`
        

    .. py:method:: update(name: str [, comment: Optional[str], expiration_time: Optional[int], id: Optional[str], ip_access_list: Optional[IpAccessList], new_name: Optional[str], owner: Optional[str], properties_kvpairs: Optional[SecurablePropertiesKvPairs], secure_connect_enablement: Optional[SecureConnectEnablementEnum]]) -> RecipientInfo


        Usage:

        .. code-block::

            import time
            
            from databricks.sdk import WorkspaceClient
            
            w = WorkspaceClient()
            
            created = w.recipients.create(name=f"sdk-{time.time_ns()}")
            
            w.recipients.update(name=created.name, comment=f"sdk-{time.time_ns()}")
            
            # cleanup
            w.recipients.delete(name=created.name)

        Updates an existing recipient in the metastore. The caller must be a metastore admin or the owner of
        the recipient. If the recipient name will be updated, the user must be both a metastore admin and the
        owner of the recipient.

        :param name: str
          Name of the recipient.
        :param comment: str (optional)
          Description about the recipient.
        :param expiration_time: int (optional)
          Expiration timestamp of the token, in epoch milliseconds.
        :param id: str (optional)
          Unique identifier of the recipient.
        :param ip_access_list: :class:`IpAccessList` (optional)
          IP addresses from which a recipient with the **TOKEN** or **OIDC_FEDERATION** authentication type
          can access shared data. For a **TOKEN** recipient, the list also restricts where the token can be
          activated. Access is allowed from any IP address when the list is not set. On update, the provided
          list replaces the existing one, and an empty list removes the restriction. The list cannot be set
          when the **authentication_type** is **DATABRICKS**.
        :param new_name: str (optional)
          New name for the recipient. .
        :param owner: str (optional)
          Username of the recipient owner. When omitted on create, the caller becomes the owner.
        :param properties_kvpairs: :class:`SecurablePropertiesKvPairs` (optional)
          Recipient properties as map of string key-value pairs. When provided in update request, the
          specified properties will override the existing properties. To add and remove properties, one would
          need to perform a read-modify-write.
        :param secure_connect_enablement: :class:`SecureConnectEnablementEnum` (optional)
          The recipient-level SecureConnect setting. Share-level settings can override it. If unset at
          creation and the metastore's ``delta_sharing_secure_connect_enablement`` is
          ``NEW_RECIPIENTS_ENABLED``, it is set to ``ENABLED``; otherwise it stays unset, which means
          disabled. Clean room recipients are created without it and follow the metastore's
          ``clean_room_secure_connect_enablement``; setting ``ENABLED`` later opts a clean room recipient in,
          but ``DISABLED`` does not opt it out. Has no effect, and is returned unset, for accounts where this
          setting is not supported.

        :returns: :class:`RecipientInfo`
        