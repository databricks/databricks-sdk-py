``w.sandbox``: Sandbox.v1
=========================
.. currentmodule:: databricks.sdk.service.sandbox

.. py:class:: SandboxExt

    Create, manage, and control the lifecycle of sandboxes -- isolated, pre-configured, low-latency Serverless
    compute environments for running code.

    .. py:method:: connect_command(name: str, command_id: str [, text: bool = True, stdout: StreamMode = StreamMode.PIPE, stderr: StreamMode = StreamMode.PIPE]) -> CommandProcess

        Return a :class:`CommandProcess` handle to a command already started in
        sandbox ``name``, such as one started by another client.

        ``command_id`` is :attr:`CommandProcess.command_id` of the original
        handle. The new handle replays the command's output from the beginning,
        then continues with live output. The server keeps a bounded amount of
        output per command, and keeps a finished command's output only briefly
        after it exits. ``text``, ``stdout``, and ``stderr`` work as in
        :meth:`execute_command`.
        

    .. py:method:: create_directory(parent: str, path: str [, parents: Optional[bool]]) -> CreateDirectoryResponse

        Creates a directory, including missing parent directories by default.

        :param parent: str
          Sandbox resource name, for example ``sandboxes/my-sandbox``.
        :param path: str
          Absolute UTF-8 path of the directory.
        :param parents: bool (optional)
          Whether to create missing parent directories. Defaults to true. When true, succeeds if the directory
          already exists.

        :returns: :class:`CreateDirectoryResponse`
        

    .. py:method:: create_sandbox(sandbox: Sandbox, sandbox_id: str) -> Sandbox

        Creates a sandbox with the given ``sandbox_id`` and starts provisioning it asynchronously. The
        response includes the sandbox's current state in ``status.state``. If the state is
        ``SANDBOX_STATE_RUNNING``, you can run commands immediately. If the state is
        ``SANDBOX_STATE_PENDING``, you can poll GetSandbox to check when the sandbox is running. A sandbox
        that fails to provision ends in ``SANDBOX_STATE_STOPPED``. Returns ALREADY_EXISTS if a sandbox with
        the same ID already exists in the workspace.

        :param sandbox: :class:`Sandbox`
          The sandbox to create. An empty body creates a sandbox with the default configuration.
        :param sandbox_id: str
          Client-supplied ID that becomes the final path segment of the resource name. It must start with a
          lowercase letter, contain only lowercase letters, digits and hyphens, end with a letter or digit,
          and be at most 63 characters long. Values shaped like a UUID are rejected.

        :returns: :class:`Sandbox`
        

    .. py:method:: delete_path(parent: str, path: str [, recursive: Optional[bool]]) -> DeletePathResponse

        Deletes a file or directory. Set ``recursive`` to delete a non-empty directory. Succeeds if the file
        or directory does not exist.

        :param parent: str
          Sandbox resource name, for example ``sandboxes/my-sandbox``.
        :param path: str
          Absolute UTF-8 path of the entry to delete.
        :param recursive: bool (optional)
          Required for a non-empty directory.

        :returns: :class:`DeletePathResponse`
        

    .. py:method:: delete_sandbox(name: str)

        Deletes a sandbox, including the data in its home directory. A pending or running sandbox is stopped
        first and is removed once the teardown completes, after which GetSandbox returns NOT_FOUND. Deleting a
        sandbox that is already being deleted succeeds.

        :param name: str
          Resource name of the sandbox to delete, in the form ``sandboxes/{sandbox_id}``.


        

    .. py:method:: download_file(parent: str, path: str [, byte_range: Optional[str], if_match: Optional[str], if_modified_since: Optional[str], if_none_match: Optional[str], if_range: Optional[str], if_unmodified_since: Optional[str]]) -> DownloadFileResponse

        Downloads a file as raw bytes. Supports byte ranges and conditional requests. Stopped sandboxes with
        persistence enabled start automatically. Symbolic links are followed.

        :param parent: str
          The sandbox resource name, in the form sandboxes/{sandbox_id}.
        :param path: str
          The absolute UTF-8 path of the file inside the sandbox.
        :param byte_range: str (optional)
          A single byte range, such as ``bytes=0-1023`` or ``bytes=-1024``. Equivalent to the Range header.
          Returns 206 for a partial download, 416 for an unsatisfiable range, or 400 for multiple ranges.
          Invalid ranges and ranges for empty files are ignored.
        :param if_match: str (optional)
          Entity tags or *. A mismatch returns 412 Precondition Failed. Equivalent to the If-Match header.
        :param if_modified_since: str (optional)
          An HTTP-date. Returns 304 if the file has not changed since this time. Ignored when If-None-Match is
          present. Equivalent to the If-Modified-Since header.
        :param if_none_match: str (optional)
          Entity tags or *. A match returns 304 Not Modified. Equivalent to the If-None-Match header.
        :param if_range: str (optional)
          A strong entity tag. A mismatch, weak entity tag, or HTTP-date causes a full download. Equivalent to
          the If-Range header.
        :param if_unmodified_since: str (optional)
          An HTTP-date. Returns 412 if the file has changed since this time. Ignored when If-Match is present.
          Equivalent to the If-Unmodified-Since header.

        :returns: :class:`DownloadFileResponse`
        

    .. py:method:: execute_command(name: str, cmd: str [, args: Optional[list[str]], envs: Optional[Dict[str, str]], text: bool = True, stdout: StreamMode = StreamMode.PIPE, stderr: StreamMode = StreamMode.PIPE, pty: Optional[PtySize]]) -> CommandProcess

        Start ``cmd`` in sandbox ``name`` and return a :class:`CommandProcess`
        handle for its output, input, and exit code.

        Returns once the command has started. ``cmd`` runs directly, not in a
        shell. With ``text=True`` (the default) output is decoded as UTF-8 into
        ``str``; pass ``text=False`` for ``bytes``. ``stdout`` and ``stderr``
        choose where each stream goes (see :class:`StreamMode`).

        Pass ``pty`` to run the command in a pseudo-terminal of that size, for
        programs that need a terminal to prompt or to write output as it is
        produced. A terminal combines the command's output on :attr:`stdout`,
        with terminal line endings (``\r\n``), so ``stderr`` must be left at
        its default. Send input, including control characters such as
        ``"\x03"`` (Ctrl-C), with ``stdin.write``.

        The start is not retried, so the command never runs twice.
        

    .. py:method:: execute_command_sync(name: str, cmd: str [, args: Optional[List[str]], envs: Optional[Dict[str, str]], execution_timeout: Optional[Duration]]) -> ExecuteCommandSyncResponse

        Runs a command in the sandbox and blocks until it exits, returning the captured stdout, stderr and
        exit code in a single response.

        Captures the first 512 KiB of stdout and stderr independently, measured as raw bytes before UTF-8
        conversion. Excess output is discarded and truncated is set without stopping the command.

        Requests are limited to 55 seconds. Use streaming command execution for longer-running commands.

        :param name: str
          Resource name of the sandbox to run the command in, in the form ``sandboxes/{sandbox_id}``. Bound
          from the URL path.
        :param cmd: str
          Program to execute (e.g. ``/bin/echo``).
        :param args: List[str] (optional)
          Arguments passed to ``cmd``.
        :param envs: Dict[str,str] (optional)
          Extra environment variables for the command's process, merged over the sandbox's default
          environment.
        :param execution_timeout: Duration (optional)
          Maximum execution duration. If omitted, the service default applies. The whole request, including
          sandbox startup, is limited to 55 seconds. Larger values are not rejected. They are lowered
          automatically to fit the time left in that limit. Expiration returns TIMED_OUT and terminates the
          command. The execution limit is separate from transport deadlines and cleanup. Zero, negative or
          invalid durations are rejected with INVALID_ARGUMENT.

        :returns: :class:`ExecuteCommandSyncResponse`
        

    .. py:method:: forward(name: str, remote_port: int [, local_port: int = 0]) -> Forward

        Forward ``127.0.0.1:<local_port>`` to an app listening on ``remote_port``
        in sandbox ``name``, and return a :class:`Forward` for the forward.

        The local listener is bound before this returns; forwarding runs on
        background threads until :meth:`Forward.close` or the end of a ``with``
        block. ``local_port=0`` picks a free port; read it from
        :attr:`Forward.local_port`.

        ``name`` is the sandbox's resource name, ``sandboxes/{sandbox_id}``; a bare
        ``{sandbox_id}`` is also accepted. :attr:`Forward.url` is the local URL
        to send requests to.

        The app must listen on ``0.0.0.0`` inside the sandbox. The sandbox refuses
        a few reserved platform ports; a request to a refused port gets a 403
        response with a message saying why. Clients speak HTTP/1.1 to
        the local port, including WebSocket upgrades; each local connection carries
        one request. Requests whose path has a ``.`` or ``..`` segment, a ``;``, a
        backslash, a control character, or an encoded ``/``, ``\``, ``%``, ``?``,
        or ``#`` get a local 400 response and are never sent, as do malformed
        heads. Requests must name ``127.0.0.1:<local_port>`` or
        ``localhost:<local_port>`` as ``Host``; requests that a page on another site
        makes a browser send get a 403, except top-level page loads. The caller's
        ``Authorization``, ``X-Databricks-*``, and ``S2S-*`` headers are not
        forwarded, and the SDK's credentials are added. On Linux, connections
        from other OS users, and ones whose user can't be read from
        ``/proc/net``, get a 403.
        

    .. py:method:: get_metadata(parent: str, path: str) -> GetMetadataResponse

        Gets file or directory metadata. For a symbolic link, returns the link's own metadata.

        :param parent: str
          Sandbox resource name, for example ``sandboxes/my-sandbox``.
        :param path: str
          Absolute UTF-8 path of the entry to inspect.

        :returns: :class:`GetMetadataResponse`
        

    .. py:method:: get_sandbox(name: str) -> Sandbox

        Retrieves a Sandbox by name.

        :param name: str
          Resource name of the sandbox to retrieve, in the form ``sandboxes/{sandbox_id}``.

        :returns: :class:`Sandbox`
        

    .. py:method:: list_commands(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> ListCommandsResponse

        Lists the tracked command executions (running and completed) in a sandbox, newest first.

        :param parent: str
          The sandbox whose commands to list, in the form ``sandboxes/{sandbox_id}``.
        :param page_size: int (optional)
          Maximum number of commands to return. The server may return fewer, even when more commands remain.
          If unspecified or 0, the server chooses a default. The server coerces larger values to its maximum.
          Must not be negative.
        :param page_token: str (optional)
          Page token returned by a previous ListCommands call. Use this to retrieve the next page of results.

        :returns: :class:`ListCommandsResponse`
        

    .. py:method:: list_directory_contents(parent: str, path: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[SandboxFileInfo]

        Lists a directory's immediate children in UTF-8 name order. Later pages may reflect concurrent
        changes.

        :param parent: str
          Sandbox resource name, for example ``sandboxes/my-sandbox``.
        :param path: str
          Absolute UTF-8 path of the directory.
        :param page_size: int (optional)
          Zero uses the default of 1000; values above 1000 are clamped to 1000.
        :param page_token: str (optional)
          The token from a prior response. Keep parent and path unchanged between pages.

        :returns: Iterator over :class:`SandboxFileInfo`
        

    .. py:method:: list_sandboxes( [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Sandbox]

        Lists the sandboxes in the workspace that are visible to the caller, including stopped sandboxes.
        Sandboxes that are being deleted are not returned.

        :param page_size: int (optional)
          Maximum number of sandboxes to return in one page. When unset or 0 the server returns up to 1000
          sandboxes; values above 5000 are reduced to 5000.
        :param page_token: str (optional)
          Page token from the ``next_page_token`` of a previous ListSandboxes response. Omit it to retrieve
          the first page.

        :returns: Iterator over :class:`Sandbox`
        

    .. py:method:: rename_path(parent: str, source: str, destination: str) -> RenamePathResponse

        Renames a file or directory. The destination must not exist and must be on the same filesystem.

        :param parent: str
          Sandbox resource name, for example ``sandboxes/my-sandbox``.
        :param source: str
          Absolute UTF-8 path to move.
        :param destination: str
          Exact absolute UTF-8 destination; it must not already exist.

        :returns: :class:`RenamePathResponse`
        

    .. py:method:: start_sandbox(name: str) -> Sandbox

        Starts a stopped sandbox with persistence enabled, restoring its home directory. Call GetSandbox until
        the state is ``SANDBOX_STATE_RUNNING`` or, if startup fails, ``SANDBOX_STATE_STOPPED``.

        :param name: str
          Resource name of the sandbox to start, in the form ``sandboxes/{sandbox_id}``.

        :returns: :class:`Sandbox`
        

    .. py:method:: stop_sandbox(name: str) -> Sandbox

        Stops a sandbox with persistence enabled, preserving its home directory for the next start. Other
        local changes are discarded. Call GetSandbox until the state is ``SANDBOX_STATE_STOPPED``. Succeeds if
        the sandbox is already stopped or stopping.

        :param name: str
          Resource name of the sandbox to stop, in the form ``sandboxes/{sandbox_id}``.

        :returns: :class:`Sandbox`
        

    .. py:method:: update_sandbox(name: str, sandbox: Sandbox, update_mask: FieldMask) -> Sandbox

        Updates mutable fields on an existing Sandbox. Allowlisted update_mask paths today: display_name,
        spec.compute.inactivity_timeout. Returns INVALID_PARAMETER_VALUE for empty masks or unknown paths;
        NOT_FOUND if the sandbox does not exist.

        :param name: str
          Resource name of the sandbox to update, in the form ``sandboxes/{sandbox_id}``.
        :param sandbox: :class:`Sandbox`
          The Sandbox resource carrying new field values. Only fields named in ``update_mask`` are read;
          unmasked fields are ignored.
        :param update_mask: FieldMask
          Field paths to update. Must be a non-empty subset of:

          - display_name
          - spec.compute.inactivity_timeout Any other path returns INVALID_PARAMETER_VALUE.

        :returns: :class:`Sandbox`
        

    .. py:method:: upload_file(parent: str, contents: BinaryIO, path: str [, overwrite: Optional[bool]])

        Uploads raw bytes to a file, creating missing parent directories and replacing existing contents by
        default. Stopped sandboxes with persistence enabled start automatically. Returns 201 Created for a new
        file or 204 No Content for a replacement.

        :param parent: str
          The sandbox resource name, in the form sandboxes/{sandbox_id}.
        :param contents: BinaryIO
          The file contents as raw bytes. An empty body creates an empty file.
        :param path: str
          The absolute UTF-8 destination path inside the sandbox.
        :param overwrite: bool (optional)
          Whether to replace an existing file. Defaults to true. When false, an existing destination returns
          412 Precondition Failed. Equivalent to ``If-None-Match: *``; conflicting options return 400.


        