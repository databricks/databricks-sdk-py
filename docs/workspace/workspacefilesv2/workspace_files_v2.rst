``w.workspace_files_v2``: WorkspaceFiles.v2
===========================================
.. currentmodule:: databricks.sdk.service.workspacefilesv2

.. py:class:: WorkspaceFilesV2API

    Lists the objects in a workspace directory, one page at a time.

    .. py:method:: list_objects(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[ObjectInfo]

        Lists the objects in a directory, one page at a time. Objects of all types are returned, including
        dashboards, Genie spaces, and other assets stored in the workspace.

        :param parent: str
          Absolute path of the directory to list, for example ``/Users/user@example.com/project``. A file or
          notebook returns ``INVALID_PARAMETER_VALUE``.
        :param page_size: int (optional)
          Maximum number of objects to return. If unset or 0, defaults to 100. Values above 1000 are lowered
          to 1000, and negative values return ``INVALID_PARAMETER_VALUE``. The service may return fewer
          objects than this value, even when more pages remain.
        :param page_token: str (optional)
          Page token from a previous ListObjects call. Provide this to retrieve the next page. ``parent`` must
          match the call that returned the token.

        :returns: Iterator over :class:`ObjectInfo`
        