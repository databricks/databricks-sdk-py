``w.zero_ops``: ZeroOps.v1
==========================
.. currentmodule:: databricks.sdk.service.zeroops

.. py:class:: ZeroOpsAPI

    Manage Genie ZeroOps Agents. ZeroOps Agents run in the background to discover issues, investigate root
    causes, and propose fixes to keep data and AI assets healthy.

    .. py:method:: create_zero_ops_agent(zero_ops_agent: ZeroOpsAgent [, zero_ops_agent_id: Optional[str]]) -> ZeroOpsAgent

        Creates a ZeroOps Agent with the specified monitoring configuration. The creator receives the
        ``CAN_MANAGE`` permission. New agents have no notifications configured.

        To make creation idempotent, specify ``zero_ops_agent_id`` and reuse it on retries. If an agent with
        that ID already exists, the request fails and leaves the agent unchanged. If you omit the ID, a retry
        can create another agent.

        The agent must run as the caller or as a service principal on which the caller has the ``CAN_USE``
        permission.

        :param zero_ops_agent: :class:`ZeroOpsAgent`
          The configuration for the new agent. Its ``name`` and output-only fields are ignored.
        :param zero_ops_agent_id: str (optional)
          Optional client-chosen ID: 1-63 lowercase ASCII letters, digits, or hyphens; for example,
          ``daily-monitor`` produces ``agents/daily-monitor``. If you omit the ID, the server generates one.
          If the ID is already in use, the API returns either ``ALREADY_EXISTS`` or
          ``RESOURCE_ALREADY_EXISTS``.

        :returns: :class:`ZeroOpsAgent`
        

    .. py:method:: delete_zero_ops_agent(name: str)

        Removes a ZeroOps Agent. Its insights will no longer be available. Monitored assets are unaffected.

        The caller must have the ``CAN_MANAGE`` permission on the agent to call this API.

        :param name: str
          The agent to remove, identified by its resource name: ``agents/{zero_ops_agent_id}``.


        

    .. py:method:: get_permission_levels(agent_id: str) -> GetZeroOpsAgentPermissionLevelsResponse

        Gets the permission levels that a user can have on an object.

        :param agent_id: str
          The ZeroOps agent for which to get or manage permissions.

        :returns: :class:`GetZeroOpsAgentPermissionLevelsResponse`
        

    .. py:method:: get_permissions(agent_id: str) -> ZeroOpsAgentPermissions

        Gets the permissions of a ZeroOps agent. ZeroOps agents can inherit permissions from their root
        object.

        :param agent_id: str
          The ZeroOps agent for which to get or manage permissions.

        :returns: :class:`ZeroOpsAgentPermissions`
        

    .. py:method:: get_zero_ops_agent(name: str) -> ZeroOpsAgent

        Retrieves details for a single ZeroOps Agent. The caller must have the ``CAN_VIEW`` permission level
        or higher on the agent.

        :param name: str
          The agent to retrieve, identified by its resource name: ``agents/{zero_ops_agent_id}``.

        :returns: :class:`ZeroOpsAgent`
        

    .. py:method:: get_zero_ops_agent_notification_subscription(name: str) -> ZeroOpsAgentNotificationSubscription

        Retrieves the notification subscription of a ZeroOps Agent. The caller must have the ``CAN_VIEW``
        permission level or higher on the agent.

        :param name: str
          The notification subscription to retrieve, identified by the resource name
          ``agents/{zero_ops_agent_id}/notificationSubscription``.

        :returns: :class:`ZeroOpsAgentNotificationSubscription`
        

    .. py:method:: list_zero_ops_agents( [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[ZeroOpsAgent]

        Lists ZeroOps Agents the caller can view (``CAN_VIEW`` permission level or higher). Result order may
        vary between listings. Following ``next_page_token`` through all pages returns every agent that
        remains visible throughout the listing.

        :param page_size: int (optional)
          Maximum number of agents to return. If ``page_size`` is omitted or set to 0, the default is 20.
          Values greater than 20 are reduced to 20; negative values return ``INVALID_PARAMETER_VALUE``. The
          service may return fewer results, including zero, with a next-page token.
        :param page_token: str (optional)
          The ``next_page_token`` returned by the previous list response. Omit it to retrieve the first page.
          Tokens are opaque and at most 4,096 ASCII characters. Use the same workspace, caller, and request
          parameters; only ``page_size`` may change. Invalid or expired tokens return
          ``INVALID_PARAMETER_VALUE``; restart listing without a token. Tokens grant no access.

        :returns: Iterator over :class:`ZeroOpsAgent`
        

    .. py:method:: set_permissions(agent_id: str [, access_control_list: Optional[List[ZeroOpsAgentAccessControlRequest]]]) -> ZeroOpsAgentPermissions

        Sets permissions on an object, replacing existing permissions if they exist. Deletes all direct
        permissions if none are specified. Objects can inherit permissions from their root object.

        :param agent_id: str
          The ZeroOps agent for which to get or manage permissions.
        :param access_control_list: List[:class:`ZeroOpsAgentAccessControlRequest`] (optional)

        :returns: :class:`ZeroOpsAgentPermissions`
        

    .. py:method:: update_permissions(agent_id: str [, access_control_list: Optional[List[ZeroOpsAgentAccessControlRequest]]]) -> ZeroOpsAgentPermissions

        Updates the permissions on a ZeroOps agent. ZeroOps agents can inherit permissions from their root
        object.

        :param agent_id: str
          The ZeroOps agent for which to get or manage permissions.
        :param access_control_list: List[:class:`ZeroOpsAgentAccessControlRequest`] (optional)

        :returns: :class:`ZeroOpsAgentPermissions`
        

    .. py:method:: update_zero_ops_agent(name: str, zero_ops_agent: ZeroOpsAgent, update_mask: FieldMask) -> ZeroOpsAgent

        Updates the configuration of a ZeroOps Agent. Set ``update_mask`` to the fields to change, or ``*`` to
        replace all mutable configuration. Changes are atomic.

        The caller must have the ``CAN_MANAGE`` permission on the agent. A request that changes ``run_as``
        must set it to the caller or to a service principal on which the caller has the ``CAN_USE``
        permission. Requests that update other fields, including ones that resend the unchanged ``run_as``,
        don't validate ``run_as``, so any user with the ``CAN_MANAGE`` permission on the agent can make them.

        :param name: str
          The agent's immutable resource name, in the format ``agents/{zero_ops_agent_id}``. Ignored when
          creating an agent; identifies the agent when updating it.
        :param zero_ops_agent: :class:`ZeroOpsAgent`
          The agent configuration with the desired changes. Set ``name`` to identify the existing agent and
          ``update_mask`` to select the fields to update.
        :param update_mask: FieldMask
          Required, non-empty paths relative to ``ZeroOpsAgent``. Supports ``*`` for full replacement of
          mutable configuration. Repeated fields are replaced as a whole. If an optional field is included in
          ``update_mask`` but omitted from the request, it is cleared. Fields outside the mask are unchanged.
          Output-only fields and their paths are ignored. Unknown fields, unknown paths, and identifier
          changes return ``INVALID_PARAMETER_VALUE``.

          Required configuration must remain valid after the update. Existing ``job_id`` and ``schema``
          selectors that reference deleted or inaccessible assets don't block updates, including when the
          client sends an updated scope. New references are rejected if the asset doesn't exist or the caller
          doesn't have access to it. Note that if the run-as identity loses access to an asset, the agent
          won't investigate any new issues with that asset, even if it remains in scope.

        :returns: :class:`ZeroOpsAgent`
        

    .. py:method:: update_zero_ops_agent_notification_subscription(name: str, zero_ops_agent_notification_subscription: ZeroOpsAgentNotificationSubscription, update_mask: FieldMask) -> ZeroOpsAgentNotificationSubscription

        Updates the notification subscription of a ZeroOps Agent. Replaces all event-to-receiver mappings. An
        empty list disables notifications.

        The caller must have the ``CAN_MANAGE`` permission on the agent and permission to use each
        notification destination.

        :param name: str
          The notification subscription's resource name, in the format
          ``agents/{zero_ops_agent_id}/notificationSubscription``.
        :param zero_ops_agent_notification_subscription: :class:`ZeroOpsAgentNotificationSubscription`
          The complete notification subscription. Set ``name`` to identify the agent's notification
          subscription. An empty ``event_subscriptions`` list disables notifications.
        :param update_mask: FieldMask
          Must be ``*`` or ``event_subscriptions``. Either replaces the whole ``event_subscriptions`` list.

        :returns: :class:`ZeroOpsAgentNotificationSubscription`
        