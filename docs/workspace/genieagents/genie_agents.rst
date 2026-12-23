``w.genie_agents``: GenieAgents.v1
==================================
.. currentmodule:: databricks.sdk.service.genieagents

.. py:class:: GenieAgentsExt

    Genie provides a no-code experience for business users, powered by AI/BI. Analysts set up Genie Agents
    that business users can use to ask questions using natural language. Genie uses data registered to Unity
    Catalog and requires at least CAN USE permission on a Pro or Serverless SQL warehouse. Also, Databricks
    Assistant must be enabled.

    .. py:method:: create_genie_agent(genie_agent: GenieAgent [, genie_agent_id: Optional[str]]) -> GenieAgent

        Creates a Genie Agent.

        :param genie_agent: :class:`GenieAgent`
          The Genie Agent to create.
        :param genie_agent_id: str (optional)
          The ID for the new Genie Agent: 32 lowercase hexadecimal characters (a UUID without dashes), not all
          zeros. Assigned by the server if omitted. Fails with ALREADY_EXISTS if the ID is in use in the
          workspace, including by a Genie Agent in the trash, or PERMISSION_DENIED if the ID belongs to a
          Genie Agent the caller can't view.

        :returns: :class:`GenieAgent`
        

    .. py:method:: create_response(agent_id: str, input: Union[str, GenieAgentResponseInputParam] [, conversation_id: Optional[str], execution_mode: Optional[GenieAgentExecutionMode], enable_viz: Optional[bool], read_timeout_seconds: Optional[float]]) -> GenieAgentResponseStream

        Ask a Genie agent a question in Agent Mode and stream its response.

        **NOTE:** This API is in Beta and may change in a future release.

        The request is sent exactly once: it is never retried, because a retry would
        start a second agent run.

        The stream yields ``response.created``, then ``response.output_item.added``, ``.updated`` and
        ``.done`` events as the agent works. It ends with one terminal event: ``response.completed`` on
        success, ``response.incomplete`` when the turn waits for the caller, or ``response.failed`` on
        failure. The service ends a response after 30 minutes.

        Closing the stream does not cancel the response. To cancel it, call
        ``WorkspaceClient.genie.genie_cancel_response``.

        When the agent has MCP connectors and a user calls the API, a turn can pause on a prompt. See
        :class:`.GenieAgentElicitationItem`.

        :param agent_id: str
          The ID of the Genie agent (the same ID as the Genie space).
        :param input: str or :class:`.GenieAgentResponseInputParam`
          The question, or a list holding exactly one :class:`.GenieAgentInputMessageParam`, or one or more
          :class:`.GenieAgentElicitationResponseParam` that answer the prompts of a paused response.
        :param conversation_id: str (optional)
          Continue this conversation. Omit to start a new one. The new ID is on the
          ``response.created`` event and on the returned stream. Required when answering a prompt.
        :param execution_mode: :class:`.GenieAgentExecutionMode` (optional)
          The mode for a new conversation. ``FLASH`` favors response speed on simple tasks and must be
          available for the workspace. Omit it, or pass ``STANDARD``, for standard Agent Mode. On a
          follow-up, omit it or repeat the conversation's mode. A different mode is refused, and changing
          it requires a new conversation.
        :param enable_viz: bool (optional)
          Pass True to ask for visualizations when they are available and fit the response. Defaults to
          False on the server.
        :param read_timeout_seconds: float (optional)
          The longest wait for the next bytes of the stream. Defaults to 600 seconds.

        :returns: :class:`.GenieAgentResponseStream`, which yields the events and holds the final response.

        :raises InvalidParameterValue: ``input`` is not exactly one user message, or a prompt answer is invalid.
        :raises BadRequest: ``execution_mode`` differs from the mode the conversation was created with.
        :raises NotFound: Agent Mode is not enabled for the workspace, Flash is not available for it, or the
          agent or the conversation does not exist.
        :raises PermissionDenied: the caller lacks CAN QUERY on the agent, or answers a prompt of a
          conversation they do not own.
        :raises ResourceConflict: a response is already being generated for this conversation.
        :raises TooManyRequests: the request was rate limited.
        

    .. py:method:: delete_genie_agent(name: str [, etag: Optional[str]])

        Deletes a Genie Agent, moving it to trash.

        :param name: str
          The resource name of the Genie Agent to delete, in the form ``agents/{genie_agent_id}``.
        :param etag: str (optional)
          Etag from a previous read. On mismatch the delete fails with ABORTED and nothing is deleted.


        

    .. py:method:: get_genie_agent(name: str) -> GenieAgent

        Gets a Genie Agent.

        :param name: str
          The resource name of the Genie Agent to retrieve, in the form ``agents/{genie_agent_id}``.

        :returns: :class:`GenieAgent`
        

    .. py:method:: list_genie_agents( [, page_size: Optional[int], page_token: Optional[str], view: Optional[GenieAgentView]]) -> Iterator[GenieAgent]

        Lists the Genie Agents in the workspace. Genie Agents created from an integration (for example, from a
        dashboard) are not listed.

        :param page_size: int (optional)
          Maximum number of Genie Agents to return per page. Defaults to 20 when unset or 0; values above 100
          are coerced to 100. Negative values are rejected with INVALID_PARAMETER_VALUE. With
          ``GENIE_AGENT_VIEW_FULL``, a smaller per-page maximum applies.
        :param page_token: str (optional)
          Pagination token from a previous response's ``next_page_token``. A token that was not returned by
          this method is rejected with INVALID_PARAMETER_VALUE.
        :param view: :class:`GenieAgentView` (optional)
          The fields to return for each Genie Agent. Defaults to ``GENIE_AGENT_VIEW_BASIC``. Use
          ``GENIE_AGENT_VIEW_FULL`` only when the Genie Agent definitions are needed, since it returns smaller
          pages.

        :returns: Iterator over :class:`GenieAgent`
        

    .. py:method:: update_genie_agent(name: str, genie_agent: GenieAgent, update_mask: FieldMask [, etag: Optional[str]]) -> GenieAgent

        Updates a Genie Agent. Only the fields named in ``update_mask`` are applied.

        :param name: str
          The resource name of the Genie Agent, in the form ``agents/{genie_agent_id}``. Ignored on create.
        :param genie_agent: :class:`GenieAgent`
          The Genie Agent to update. Its ``name`` identifies the resource; fields named in ``update_mask`` are
          applied.
        :param update_mask: FieldMask
          The set of fields to update. The mask is required and must name at least one field; an empty or
          absent mask is rejected with INVALID_PARAMETER_VALUE, as is a path that is not an updatable field.

          A field named in the mask takes the value from ``genie_agent``, even when it is unset there: an
          unset ``description`` is cleared; an unset ``display_name``, ``warehouse_id``, or ``definition`` is
          rejected with INVALID_PARAMETER_VALUE; an unset ``parent_path`` is cleared without moving the Genie
          Agent. ``definition`` is replaced as a whole.

          The special value ``*`` replaces the whole Genie Agent, as if every updatable field were named. It
          must be the only path in the mask. Prefer naming fields explicitly: with ``*``, any field added to
          Genie Agent later is also replaced, so a client unaware of it may clear it.
        :param etag: str (optional)
          Etag from a previous read. On mismatch the update fails with ABORTED (metadata changes may already
          be applied); get the Genie Agent and retry. The update can also fail with TEMPORARILY_UNAVAILABLE;
          retry it.

        :returns: :class:`GenieAgent`
        