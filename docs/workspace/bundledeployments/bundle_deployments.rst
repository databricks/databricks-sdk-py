``w.bundle_deployments``: BundleDeployments.v1
==============================================
.. currentmodule:: databricks.sdk.service.bundledeployments

.. py:class:: BundleDeploymentsAPI

    Service for managing bundle deployment metadata.

    .. py:method:: batch_update_operations(parent: str, requests: List[UpdateOperationRequest]) -> BatchUpdateOperationsResponse

        Updates between 1 and 20 operations belonging to the same in-progress version atomically.

        Each request follows the update mask and sequence_id rules of UpdateOperation. Every operation must be
        distinct and belong to parent. If any update fails, none of the operations or their resources are
        changed. Updated operations are returned in the same order as the requests. Clients should keep the
        total serialized request below 1 MiB.

        :param parent: str
          The parent version. Format: deployments/{deployment_id}/versions/{version_id}
        :param requests: List[:class:`UpdateOperationRequest`]
          Provide between 1 and 20 updates. Operations must be distinct and belong to parent. Clients should
          keep the total serialized request size below 1 MiB.

        :returns: :class:`BatchUpdateOperationsResponse`
        

    .. py:method:: check_enrollments(features: List[str]) -> CheckEnrollmentsResponse

        Reports which of the requested features the calling workspace is enrolled in. If the call fails or the
        method is not available, treat the workspace as not enrolled in any feature.

        :param features: List[str]
          Names of the features to check, for example ``record_history_auto``. Provide at least 1 and at most
          100 names. Duplicates are ignored.

        :returns: :class:`CheckEnrollmentsResponse`
        

    .. py:method:: complete_version(name: str, completion_reason: VersionComplete [, force: Optional[bool]]) -> Version

        Marks a version as complete and releases the deployment lock.

        The server atomically:

        1. Sets the version status to the provided terminal status.
        2. Sets ``complete_time`` to the current server timestamp.
        3. Releases the lock on the parent deployment.
        4. Updates the parent deployment's ``status`` and ``last_version_id``.

        :param name: str
          The name of the version to complete. Format: deployments/{deployment_id}/versions/{version_id}
        :param completion_reason: :class:`VersionComplete`
          The reason for completing the version. Must be VERSION_COMPLETE_SUCCESS or VERSION_COMPLETE_FAILURE.
        :param force: bool (optional)
          If true, force-completes the version even if the caller is not the original creator.

        :returns: :class:`Version`
        

    .. py:method:: create_deployment(deployment: Deployment) -> Deployment

        Creates a new deployment in the workspace.

        :param deployment: :class:`Deployment`
          The deployment to create. ``initial_parent_path`` is required. ``display_name``, ``target_name``,
          ``deployment_mode``, and ``workspace_info`` may be set; every other field is assigned by the service
          and ignored on input.

        :returns: :class:`Deployment`
        

    .. py:method:: create_version(parent: str, version: Version, version_id: str) -> Version

        Creates a new version under a deployment.

        Creating a version acquires an exclusive lock on the deployment, preventing concurrent deploys. The
        caller provides a ``version_id``, a numeric string that must be numerically greater than the
        deployment's most recent version, and sets the version's ``previous_version_id`` to the deployment's
        most recent version (leaving it unset for the first version), which the server validates to detect
        concurrent deploys.

        The caller also provides the full set of ``operations`` planned for this version, each identified by a
        ``resource_key`` and an ``action_type``. The server records one operation per resource in
        ``OPERATION_STATUS_PENDING`` in the same transaction as the version, so the plan is captured
        atomically. The outcome of each operation is recorded later via UpdateOperation as the resource is
        applied; the set of operations cannot be changed after the version is created.

        :param parent: str
          The parent deployment where this version will be created. Format: deployments/{deployment_id}
        :param version: :class:`Version`
          The version to create.
        :param version_id: str
          The ID to use for the version, which becomes the final component of the version's resource name. A
          numeric string (base-10, fits in a signed 64-bit integer) chosen by the caller; must be greater than
          or equal to 1. Must be numerically greater than the deployment's most recent version (see
          ``version.previous_version_id``); it does not need to start at 1 or increase by exactly 1. If the
          value is not numerically greater, the server returns ``INVALID_PARAMETER_VALUE``.

        :returns: :class:`Version`
        

    .. py:method:: delete_deployment(name: str)

        Deletes a deployment.

        :param name: str
          Resource name of the deployment to delete. Format: deployments/{deployment_id}


        

    .. py:method:: get_deployment(name: str) -> Deployment

        Retrieves a deployment by its resource name.

        :param name: str
          Resource name of the deployment to retrieve. Format: deployments/{deployment_id}

        :returns: :class:`Deployment`
        

    .. py:method:: get_operation(name: str) -> Operation

        Retrieves a resource operation by its resource name.

        :param name: str
          The name of the resource operation to retrieve. Format:
          deployments/{deployment_id}/versions/{version_id}/operations/{resource_key}

        :returns: :class:`Operation`
        

    .. py:method:: get_resource(name: str) -> Resource

        Retrieves a deployment resource by its resource name.

        :param name: str
          The name of the resource to retrieve. Format: deployments/{deployment_id}/resources/{resource_key}

        :returns: :class:`Resource`
        

    .. py:method:: get_version(name: str) -> Version

        Retrieves a version by its resource name.

        :param name: str
          The name of the version to retrieve. Format: deployments/{deployment_id}/versions/{version_id}

        :returns: :class:`Version`
        

    .. py:method:: heartbeat(name: str) -> HeartbeatResponse

        Sends a heartbeat to renew the lock held by a version.

        The server validates that the version is the active (non-terminal) version on the parent deployment
        and resets the lock expiry. If the lock has already expired or the version is no longer active, the
        server returns ``ABORTED``.

        :param name: str
          The version whose lock to renew. Format: deployments/{deployment_id}/versions/{version_id}

        :returns: :class:`HeartbeatResponse`
        

    .. py:method:: list_deployments( [, page_size: Optional[int], page_token: Optional[str], show_deleted: Optional[bool]]) -> Iterator[Deployment]

        Lists deployments in the workspace.

        :param page_size: int (optional)
          The maximum number of deployments to return. The service may return fewer than this value. If
          unspecified, at most 20 deployments will be returned. The maximum value is 1000; values above 1000
          will be coerced to 1000.
        :param page_token: str (optional)
          A page token, received from a previous ``ListDeployments`` call. Provide this to retrieve the
          subsequent page.
        :param show_deleted: bool (optional)
          Whether to include soft-deleted deployments in the response. Defaults to false. When true, returns
          both live and soft-deleted deployments visible to the caller, subject to the filter. Soft-deleted
          deployments have status ``DEPLOYMENT_STATUS_DELETED``.

        :returns: Iterator over :class:`Deployment`
        

    .. py:method:: list_operations(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Operation]

        Lists resource operations under a version.

        :param parent: str
          The parent version. Format: deployments/{deployment_id}/versions/{version_id}
        :param page_size: int (optional)
          The maximum number of operations to return. The service may return fewer than this value. If
          unspecified, at most 50 operations will be returned. The maximum value is 1000; values above 1000
          will be coerced to 1000.
        :param page_token: str (optional)
          A page token, received from a previous ``ListOperations`` call. Provide this to retrieve the
          subsequent page.

        :returns: Iterator over :class:`Operation`
        

    .. py:method:: list_resources(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Resource]

        Lists resources under a deployment.

        :param parent: str
          The parent deployment. Format: deployments/{deployment_id}
        :param page_size: int (optional)
          The maximum number of resources to return. The service may return fewer than this value. If
          unspecified, at most 50 resources will be returned. The maximum value is 1000; values above 1000
          will be coerced to 1000.
        :param page_token: str (optional)
          A page token, received from a previous ``ListResources`` call. Provide this to retrieve the
          subsequent page.

        :returns: Iterator over :class:`Resource`
        

    .. py:method:: list_versions(parent: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[Version]

        Lists versions under a deployment, ordered numerically by version_id descending (most recent first).

        :param parent: str
          The parent deployment. Format: deployments/{deployment_id}
        :param page_size: int (optional)
          The maximum number of versions to return. The service may return fewer than this value. If
          unspecified, at most 20 versions will be returned. The maximum value is 100; values above 100 will
          be coerced to 100.
        :param page_token: str (optional)
          A page token, received from a previous ``ListVersions`` call. Provide this to retrieve the
          subsequent page.

        :returns: Iterator over :class:`Version`
        

    .. py:method:: update_deployment(name: str, deployment: Deployment, update_mask: FieldMask) -> Deployment

        Updates a deployment.

        :param name: str
          Resource name of the deployment. Format: deployments/{deployment_id}
        :param deployment: :class:`Deployment`
          The deployment to update. Its ``name`` selects the deployment; the fields named in ``update_mask``
          carry the new values. All other fields are ignored.
        :param update_mask: FieldMask
          The fields to update; supported paths are ``display_name``, ``deployment_mode``, ``target_name``,
          ``workspace_info``, and ``sibling_targets``. An empty mask or any other path returns
          INVALID_PARAMETER_VALUE.

        :returns: :class:`Deployment`
        

    .. py:method:: update_operation(name: str, operation: Operation, update_mask: FieldMask) -> Operation

        Updates a resource operation's mutable fields.

        ``state``, ``error_message``, ``resource_id``, ``status``, and ``dashboard_metadata`` may be updated,
        independently; ``update_mask`` must contain only those paths. All other fields are immutable. The
        update is guarded by an optimistic-concurrency check: the caller sets ``operation.sequence_id`` to the
        value it last observed, and the server rejects the update with ``ABORTED`` if the operation has been
        modified since. On success the server increments ``sequence_id``; updates to ``state``,
        ``resource_id``, and ``dashboard_metadata`` are mirrored onto the corresponding deployment-level
        resource. Listing ``state`` in ``update_mask`` with no value clears it, which removes the tracked
        resource, so a delete or unbind that succeeds must clear ``state``. The parent version must be in
        progress, and after the update is applied a succeeded operation cannot carry an ``error_message``. See
        the ``state`` and ``resource_id`` fields for the rest.

        :param name: str
          Resource name of the operation. Format:
          deployments/{deployment_id}/versions/{version_id}/operations/{resource_key}
        :param operation: :class:`Operation`
          The operation to update. Its ``name`` selects the operation; the fields named in ``update_mask``
          carry the new values; and ``sequence_id`` carries the optimistic-concurrency precondition (see the
          field docs on Operation). All other fields are ignored.
        :param update_mask: FieldMask
          The set of fields to update. Required; supported paths are ``state``, ``error_message``,
          ``resource_id``, ``status``, and ``dashboard_metadata``. An empty mask or any other path is rejected
          with INVALID_PARAMETER_VALUE.

          The field mask must be a single string, with multiple fields separated by commas (no spaces). The
          field path is relative to the resource object, using a dot (``.``) to navigate sub-fields (e.g.,
          ``author.given_name``). Specification of elements in sequence or map fields is not allowed, as only
          the entire collection field can be specified. Field names must exactly match the resource field
          names.

          A field mask of ``*`` indicates full replacement. It’s recommended to always explicitly list the
          fields being updated and avoid using ``*`` wildcards, as it can lead to unintended results if the
          API changes in the future.

        :returns: :class:`Operation`
        