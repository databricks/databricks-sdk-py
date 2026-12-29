``w.apps``: Apps
================
.. currentmodule:: databricks.sdk.service.apps

.. py:class:: AppsAPI

    Apps run directly on a customer's Databricks instance, integrate with their data, use and extend
    Databricks services, and enable users to interact through single sign-on.

    .. py:method:: create(app: App [, no_compute: Optional[bool]]) -> Wait[App]

        Creates a new app.

        :param app: :class:`App`
        :param no_compute: bool (optional)
          If true, the app will not be started after creation.

        :returns:
          Long-running operation waiter for :class:`App`.
          See :method:wait_get_app_active for more details.
        

    .. py:method:: create_and_wait(app: App [, no_compute: Optional[bool], timeout: datetime.timedelta = 0:20:00]) -> App


    .. py:method:: create_space(space: Space) -> CreateSpaceOperation

        Creates a new app space.

        :param space: :class:`Space`

        :returns: :class:`Operation`
        

    .. py:method:: create_update(app_name: str, update_mask: str [, app: Optional[App]]) -> Wait[AppUpdate]

        Creates an app update and starts the update process. The update process is asynchronous and the status
        of the update can be checked with the GetAppUpdate method.

        :param app_name: str
          The name of the app to update.
        :param update_mask: str
          Comma-separated names of the ``app`` fields to update, such as ``description`` or ``resources``. A
          field named in the mask but absent from ``app`` is cleared, except ``compute_size``, which resets to
          ``MEDIUM``. Sent in the request body together with ``app``. Name ``custom_domains`` explicitly to
          update it; a ``*`` mask excludes it. Apps in a space can update ``description`` and, when supported
          by the space, ``resources``.

          The field mask must be a single string, with multiple fields separated by commas (no spaces). The
          field path is relative to the resource object, using a dot (``.``) to navigate sub-fields (e.g.,
          ``author.given_name``). Specification of elements in sequence or map fields is not allowed, as only
          the entire collection field can be specified. Field names must exactly match the resource field
          names.

          A field mask of ``*`` indicates full replacement. It’s recommended to always explicitly list the
          fields being updated and avoid using ``*`` wildcards, as it can lead to unintended results if the
          API changes in the future.
        :param app: :class:`App` (optional)
          The new values for the app. Only the fields named in ``update_mask`` are applied; the others must
          still be valid.

        :returns:
          Long-running operation waiter for :class:`AppUpdate`.
          See :method:wait_get_update_app_succeeded for more details.
        

    .. py:method:: create_update_and_wait(app_name: str, update_mask: str [, app: Optional[App], timeout: datetime.timedelta = 0:20:00]) -> AppUpdate


    .. py:method:: delete(name: str) -> App

        Deletes an app and the dedicated service principal created for it.

        :param name: str
          The name of the app.

        :returns: :class:`App`
        

    .. py:method:: delete_app_thumbnail(name: str)

        Deletes the thumbnail for an app. Requires the CAN MANAGE permission on the app.

        :param name: str
          The name of the app.


        

    .. py:method:: delete_space(name: str) -> DeleteSpaceOperation

        Deletes the app space with the supplied name. Spaces are identified by name, not by id. The
        workspace's default space can't be deleted.

        :param name: str
          The name of the app space.

        :returns: :class:`Operation`
        

    .. py:method:: deploy(app_name: str, app_deployment: AppDeployment) -> Wait[AppDeployment]

        Creates an app deployment for the app with the supplied name. The call returns while the deployment is
        still ``IN_PROGRESS``; poll the deployment until it reaches a terminal state. The request fails with
        RESOURCE_CONFLICT if another deployment of the same app is still pending and has not timed out.

        :param app_name: str
          The name of the app.
        :param app_deployment: :class:`AppDeployment`
          The app deployment configuration.

        :returns:
          Long-running operation waiter for :class:`AppDeployment`.
          See :method:wait_get_deployment_app_succeeded for more details.
        

    .. py:method:: deploy_and_wait(app_name: str, app_deployment: AppDeployment, timeout: datetime.timedelta = 0:20:00) -> AppDeployment


    .. py:method:: get(name: str) -> App

        Retrieves information for the app with the supplied name.

        :param name: str
          The name of the app.

        :returns: :class:`App`
        

    .. py:method:: get_app_deployment_scan_finding(name: str) -> AppDeploymentScanFinding

        Retrieves a single security scan finding for an app deployment.

        :param name: str
          The resource name of the finding, in the form
          ``apps/{app}/deployments/{deployment}/scanFindings/{finding_id}``.

        :returns: :class:`AppDeploymentScanFinding`
        

    .. py:method:: get_deployment(app_name: str, deployment_id: str) -> AppDeployment

        Retrieves information for the app deployment with the supplied name and deployment id.

        :param app_name: str
          The name of the app.
        :param deployment_id: str
          The unique id of the deployment.

        :returns: :class:`AppDeployment`
        

    .. py:method:: get_permission_levels(app_name: str) -> GetAppPermissionLevelsResponse

        Gets the permission levels that a user can have on an object.

        :param app_name: str
          The app for which to get or manage permissions.

        :returns: :class:`GetAppPermissionLevelsResponse`
        

    .. py:method:: get_permissions(app_name: str) -> AppPermissions

        Gets the permissions of an app. Apps can inherit permissions from their root object.

        :param app_name: str
          The app for which to get or manage permissions.

        :returns: :class:`AppPermissions`
        

    .. py:method:: get_space(name: str) -> Space

        Retrieves information for the app space with the supplied name. Spaces are identified by name, not by
        id.

        :param name: str
          The name of the app space.

        :returns: :class:`Space`
        

    .. py:method:: get_space_operation(name: str) -> Operation

        Gets the status of an app space update operation.

        :param name: str
          The name of the operation resource.

        :returns: :class:`Operation`
        

    .. py:method:: get_update(app_name: str) -> AppUpdate

        Gets the status of an app update.

        :param app_name: str
          The name of the app.

        :returns: :class:`AppUpdate`
        

    .. py:method:: list( [, page_size: Optional[int], page_token: Optional[str], space: Optional[str]]) -> Iterator[App]

        Lists all apps in the workspace.

        :param page_size: int (optional)
          Upper bound for items returned.
        :param page_token: str (optional)
          Opaque token from a previous response. Omit it to request the first page. If a token is rejected,
          restart the listing without it.
        :param space: str (optional)
          Filter apps by app space name. When specified, only apps belonging to this space are returned.

        :returns: Iterator over :class:`App`
        

    .. py:method:: list_app_deployment_scan_findings(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[AppDeploymentScanFinding]

        Lists the security scan findings for an app deployment.

        :param parent: str
          The parent deployment whose findings to list, in the form ``apps/{app}/deployments/{deployment}``.
        :param page_size: int (optional)
          Upper bound for the number of findings returned.
        :param page_token: str (optional)
          Pagination token to request the next page. Requests the first page if absent.

        :returns: Iterator over :class:`AppDeploymentScanFinding`
        

    .. py:method:: list_deployments(app_name: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[AppDeployment]

        Lists all app deployments for the app with the supplied name. The history holds only the app's most
        recent deployments.

        :param app_name: str
          The name of the app.
        :param page_size: int (optional)
          Upper bound for items returned. The default is 100 and the maximum is 1000.
        :param page_token: str (optional)
          Pagination token to go to the next page of deployments. Requests first page if absent.

        :returns: Iterator over :class:`AppDeployment`
        

    .. py:method:: list_spaces( [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Space]

        Lists all app spaces in the workspace.

        :param page_size: int (optional)
          Upper bound for items returned.
        :param page_token: str (optional)
          Pagination token to go to the next page of app spaces. Requests first page if absent.

        :returns: Iterator over :class:`Space`
        

    .. py:method:: rollback(name: str, deployment_id: str) -> Wait[AppDeployment]

        Rolls back an app to a previously succeeded deployment. For scalable/container apps this relaunches
        the image the target deployment already built, skipping the source download and build phases, so a
        rollback is significantly faster than a fresh deployment.

        :param name: str
          The name of the app to roll back.
        :param deployment_id: str
          The id of the succeeded deployment to roll back to.

        :returns:
          Long-running operation waiter for :class:`AppDeployment`.
          See :method:wait_get_deployment_app_succeeded for more details.
        

    .. py:method:: rollback_and_wait(name: str, deployment_id: str, timeout: datetime.timedelta = 0:20:00) -> AppDeployment


    .. py:method:: set_permissions(app_name: str [, access_control_list: Optional[List[AppAccessControlRequest]]]) -> AppPermissions

        Sets permissions on an object, replacing existing permissions if they exist. Deletes all direct
        permissions if none are specified. Objects can inherit permissions from their root object.

        :param app_name: str
          The app for which to get or manage permissions.
        :param access_control_list: List[:class:`AppAccessControlRequest`] (optional)

        :returns: :class:`AppPermissions`
        

    .. py:method:: start(name: str) -> Wait[App]

        Start the last active deployment of the app in the workspace.

        :param name: str
          The name of the app.

        :returns:
          Long-running operation waiter for :class:`App`.
          See :method:wait_get_app_active for more details.
        

    .. py:method:: start_and_wait(name: str, timeout: datetime.timedelta = 0:20:00) -> App


    .. py:method:: stop(name: str) -> Wait[App]

        Stops the active deployment of the app in the workspace.

        :param name: str
          The name of the app.

        :returns:
          Long-running operation waiter for :class:`App`.
          See :method:wait_get_app_stopped for more details.
        

    .. py:method:: stop_and_wait(name: str, timeout: datetime.timedelta = 0:20:00) -> App


    .. py:method:: update(name: str, app: App) -> App

        Updates the app with the supplied name. Omitted ``description``, ``resources``, ``user_api_scopes``,
        ``telemetry_export_destinations``, and ``git_repository`` are cleared. Include their current values to
        preserve them. Clearing ``git_repository`` also resets the default git source and source code path,
        and the request is rejected when git-backed apps are enforced for the workspace. Omission behavior for
        other fields is field-specific. For partial updates, use the Create an app update API (``POST
        /api/2.0/apps/{app_name}/update``) with an explicit ``update_mask``.

        :param name: str
          The name of the app. The name must contain only lowercase alphanumeric characters and hyphens. It
          must be unique within the workspace.
        :param app: :class:`App`

        :returns: :class:`App`
        

    .. py:method:: update_app_deployment_scan_finding(name: str, app_deployment_scan_finding: AppDeploymentScanFinding, update_mask: FieldMask) -> AppDeploymentScanFinding

        Updates the triage status (resolved / ignored / in-progress) of a single scan finding.

        :param name: str
          The resource name of the finding, in the form
          ``apps/{app}/deployments/{deployment}/scanFindings/{finding_id}``.
        :param app_deployment_scan_finding: :class:`AppDeploymentScanFinding`
          The finding to update. ``name`` identifies the finding and ``status`` is the new triage status.
        :param update_mask: FieldMask
          The fields to update. Must be exactly ``status``, the only updatable field on a scan finding.

        :returns: :class:`AppDeploymentScanFinding`
        

    .. py:method:: update_app_thumbnail(name: str [, app_thumbnail: Optional[AppThumbnail]]) -> AppThumbnail

        Sets or replaces the thumbnail for an app. Requires the CAN MANAGE permission on the app. The response
        is an empty object and does not include the stored image.

        :param name: str
          The name of the app.
        :param app_thumbnail: :class:`AppThumbnail` (optional)
          The app thumbnail to set.

        :returns: :class:`AppThumbnail`
        

    .. py:method:: update_permissions(app_name: str [, access_control_list: Optional[List[AppAccessControlRequest]]]) -> AppPermissions

        Updates the permissions on an app. Apps can inherit permissions from their root object.

        :param app_name: str
          The app for which to get or manage permissions.
        :param access_control_list: List[:class:`AppAccessControlRequest`] (optional)

        :returns: :class:`AppPermissions`
        

    .. py:method:: update_space(name: str, space: Space, update_mask: FieldMask) -> UpdateSpaceOperation

        Updates the app space with the supplied name. Spaces are identified by name, not by id. The
        workspace's default space can't be updated. The update process is asynchronous and the status of the
        update can be checked with the GetSpaceOperation method.

        :param name: str
          The name of the app space. The name must contain only lowercase alphanumeric characters and hyphens.
          It must be unique within the workspace. It can't start or end with a hyphen, and it can't be changed
          after the space is created.
        :param space: :class:`Space`
        :param update_mask: FieldMask
          Comma-separated names of the ``space`` fields to update, such as ``description`` or ``resources``. A
          field named in the mask but absent from ``space`` is cleared. Sent as a query parameter, not in the
          ``space`` body.

        :returns: :class:`Operation`
        

    .. py:method:: wait_get_app_active(name: str, timeout: datetime.timedelta = 0:20:00, callback: Optional[Callable[[App], None]]) -> App


    .. py:method:: wait_get_app_stopped(name: str, timeout: datetime.timedelta = 0:20:00, callback: Optional[Callable[[App], None]]) -> App


    .. py:method:: wait_get_deployment_app_succeeded(app_name: str, deployment_id: str, timeout: datetime.timedelta = 0:20:00, callback: Optional[Callable[[AppDeployment], None]]) -> AppDeployment


    .. py:method:: wait_get_update_app_succeeded(app_name: str, timeout: datetime.timedelta = 0:20:00, callback: Optional[Callable[[AppUpdate], None]]) -> AppUpdate
