``w.genie_migrate``: GenieMigrate.v1
====================================
.. currentmodule:: databricks.sdk.service.geniemigrate

.. py:class:: GenieMigrateAPI

    Use the Genie Migrate API to create and manage migration projects and the source files to convert.

    .. py:method:: add_files(name: str, sources: List[SourceFileRef]) -> AddProjectFilesResponse

        Adds source files to a migration project. Files that are already in the project are skipped and keep
        their conversion results.

        :param name: str
          The resource name of the project, in the format ``projects/{project_id}``. For example,
          ``projects/123``.
        :param sources: List[:class:`SourceFileRef`]
          The files to add, at most 500 per request. List each file once. Files already in the project are
          skipped and keep their conversion results.

        :returns: :class:`AddProjectFilesResponse`
        

    .. py:method:: cancel_operation(name: str)

        Requests cancellation of a long-running operation. Requires ``CAN_EDIT`` permission on the project.
        Cancellation is best effort: the operation can complete before cancellation takes effect. Call
        ``GetOperation`` to see its final state.

        :param name: str
          The name of the operation resource to be cancelled.


        

    .. py:method:: convert_project_files(parent: str [, names: Optional[List[str]], skill_selection: Optional[SkillSelection], start_over: Optional[bool]]) -> ConvertProjectFilesOperation

        Converts files of a migration project in a background job. Returns an operation; poll it with
        ``GetOperation``. The operation's metadata is the current ``ConversionRun``, with the run's state and
        the status of each file. When the run completes, the operation's response is a
        ``ConvertProjectFilesResponse``. A failed or cancelled run sets the operation's ``error`` instead.
        Files that fail to convert don't fail the run. To stop a conversion, call ``CancelOperation``.

        :param parent: str
          The resource name of the project whose files to convert, in the format ``projects/{project_id}``.
          For example, ``projects/123``.
        :param names: List[str] (optional)
          The files to convert, 1 to 500 per request, in the format ``projects/{project_id}/files/{file_id}``.
          For example, ``projects/123/files/789``. All files must belong to ``parent``.
        :param skill_selection: :class:`SkillSelection` (optional)
          Which custom skills the conversion uses. Omit it to discover skills automatically. To use only
          specific skills, or none, set ``mode`` to ``EXPLICIT`` and list the skill folders in ``paths``.
        :param start_over: bool (optional)
          Whether to convert each selected file from scratch instead of continuing from its previous results
          (changes, to-do items, blockers, and notes). Supported only for SQL-source projects with target
          framework ``TARGET_FRAMEWORK_SQL`` or ``TARGET_FRAMEWORK_PYSPARK``. Defaults to ``false``.

        :returns: :class:`Operation`
        

    .. py:method:: create(project: Project) -> Project

        Creates a migration project in a workspace folder. The server assigns the project ID. Add source files
        to the project with ``AddProjectFiles``.

        :param project: :class:`Project`
          The project to create. The server sets ``name`` in the response.

        :returns: :class:`Project`
        

    .. py:method:: delete(name: str)

        Moves a migration project to the workspace trash.

        :param name: str
          The resource name of the project, in the format ``projects/{project_id}``. For example,
          ``projects/123``.


        

    .. py:method:: get(name: str) -> Project

        Gets a migration project, including its conversion settings and whether they're locked. To list the
        project's source files, call ``ListProjectFiles``. To track a conversion, call ``GetOperation``.

        :param name: str
          The resource name of the project, in the format ``projects/{project_id}``. For example,
          ``projects/123``.

        :returns: :class:`Project`
        

    .. py:method:: get_file(name: str) -> ProjectFile

        Gets a file of a migration project, including its changes, to-do items, blockers, and notes. Requires
        ``CAN_READ`` permission on the project and, once the file is converted, on the converted file.

        :param name: str
          The resource name of the file, in the format ``projects/{project_id}/files/{file_id}``. For example,
          ``projects/123/files/789``.

        :returns: :class:`ProjectFile`
        

    .. py:method:: get_operation(name: str) -> Operation

        Gets the latest state of a long-running operation, such as a conversion started by
        ``ConvertProjectFiles``. Operation names have the format
        ``projects/{project_id}/operations/{operation_id}``; treat the operation ID as opaque. Requires
        ``CAN_READ`` permission on the project.

        :param name: str
          The name of the operation resource.

        :returns: :class:`Operation`
        

    .. py:method:: list( [, filter: Optional[str], page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Project]

        Lists the migration projects in the workspace that the caller can read. To list one folder's projects,
        set ``filter``.

        Returns project summaries without conversion settings; call ``GetProject`` for the full project. A
        page can be empty even when more pages follow, so keep requesting pages until ``next_page_token`` is
        empty.

        :param filter: str (optional)
          Lists only the projects directly in this folder, as ``folder = "folders/{folder_id}"``. For example,
          ``folder = "folders/456"``. No other filter is supported.
        :param page_size: int (optional)
          The maximum number of projects to return, at most 500. Defaults to 100 if omitted, zero, or
          negative.
        :param page_token: str (optional)
          The ``next_page_token`` from a previous response. Omit it for the first page. Use the same
          ``filter`` for every page.

        :returns: Iterator over :class:`Project`
        

    .. py:method:: list_files(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[ProjectFile]

        Lists the files of a migration project with their latest conversion statuses. To read a file's
        changes, to-do items, blockers, and notes, call ``GetProjectFile``. A page can have fewer files than
        requested, or none, even when more pages follow; keep requesting pages until ``next_page_token`` is
        empty.

        :param parent: str
          The resource name of the project, in the format ``projects/{project_id}``. For example,
          ``projects/123``.
        :param page_size: int (optional)
          The maximum number of files to return. Defaults to 500 if omitted, zero, or negative.
        :param page_token: str (optional)
          The ``next_page_token`` from a previous response. Omit it for the first page. Use it only with the
          same ``parent``.

        :returns: Iterator over :class:`ProjectFile`
        

    .. py:method:: remove_files(name: str [, names: Optional[List[str]]]) -> RemoveProjectFilesResponse

        Removes files from a migration project by their resource names. The source files and their converted
        output stay in the workspace.

        :param name: str
          The resource name of the project, in the format ``projects/{project_id}``. For example,
          ``projects/123``.
        :param names: List[str] (optional)
          The files to remove, by ``ProjectFile.name``, at most 10 per request. For example,
          ``projects/123/files/789``. Every file must belong to the project in ``name``.

        :returns: :class:`RemoveProjectFilesResponse`
        

    .. py:method:: review_project_files(parent: str, names: List[str]) -> ReviewProjectFilesResponse

        Marks files of a migration project as reviewed, accepting their converted output. Each file's status
        becomes ``FILE_STATUS_REVIEWED``. To convert a reviewed file again, unreview it first.

        :param parent: str
          The resource name of the project, in the format ``projects/{project_id}``. For example,
          ``projects/123``. Every file in ``names`` must belong to this project.
        :param names: List[str]
          The files to review: 1 to 100 distinct file resource names, in the format
          ``projects/{project_id}/files/{file_id}``. For example, ``projects/123/files/789``.

        :returns: :class:`ReviewProjectFilesResponse`
        

    .. py:method:: unreview_project_files(parent: str, names: List[str]) -> UnreviewProjectFilesResponse

        Removes the reviewed status from files of a migration project. Each file returns to the status it had
        before it was reviewed.

        :param parent: str
          The resource name of the project, in the format ``projects/{project_id}``. For example,
          ``projects/123``. Every file in ``names`` must belong to this project.
        :param names: List[str]
          The files to unreview: 1 to 100 distinct file resource names, in the format
          ``projects/{project_id}/files/{file_id}``. For example, ``projects/123/files/789``.

        :returns: :class:`UnreviewProjectFilesResponse`
        

    .. py:method:: update(name: str, project: Project, update_mask: FieldMask) -> Project

        Updates a migration project. Only the fields listed in ``update_mask`` change, and the mask can't be
        empty. When ``changes_locked`` is ``true``, the source dialect and target framework can't be changed.

        :param name: str
          The resource name of the project, in the format ``projects/{project_id}``. For example,
          ``projects/123``. The server assigns it when the project is created.
        :param project: :class:`Project`
          The project to update, identified by ``name``.
        :param update_mask: FieldMask
          The fields to update. Supported fields are ``display_name``, ``project_config.source_dialect``,
          ``project_config.target_framework``, and ``project_config.lineage_location``. ``project_config`` and
          ``*`` update all three ``project_config`` fields and can't be combined with ``display_name``.

        :returns: :class:`Project`
        