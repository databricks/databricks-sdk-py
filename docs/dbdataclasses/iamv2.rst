Identity and Access Management
==============================

These dataclasses are used in the SDK to represent API requests and responses for services in the ``databricks.sdk.service.iamv2`` module.

.. py:currentmodule:: databricks.sdk.service.iamv2
.. autoclass:: DirectGroupMember
   :members:
   :undoc-members:

.. py:class:: Entitlement

   A permission to use part of a Databricks workspace.

   .. py:attribute:: ALLOW_CLUSTER_CREATE
      :value: "ALLOW_CLUSTER_CREATE"

   .. py:attribute:: ALLOW_INSTANCE_POOL_CREATE
      :value: "ALLOW_INSTANCE_POOL_CREATE"

   .. py:attribute:: DATABRICKS_SQL_ACCESS
      :value: "DATABRICKS_SQL_ACCESS"

   .. py:attribute:: WORKSPACE_ACCESS
      :value: "WORKSPACE_ACCESS"

   .. py:attribute:: WORKSPACE_ADMIN
      :value: "WORKSPACE_ADMIN"

   .. py:attribute:: WORKSPACE_CONSUME
      :value: "WORKSPACE_CONSUME"

.. autoclass:: ExactMatchRule
   :members:
   :undoc-members:

.. autoclass:: ExternalGroup
   :members:
   :undoc-members:

.. autoclass:: ExternalServicePrincipal
   :members:
   :undoc-members:

.. autoclass:: ExternalUser
   :members:
   :undoc-members:

.. autoclass:: FullName
   :members:
   :undoc-members:

.. autoclass:: Group
   :members:
   :undoc-members:

.. py:class:: GroupMembershipSource

   Where a group membership comes from.

   .. py:attribute:: IDENTITY_PROVIDER
      :value: "IDENTITY_PROVIDER"

   .. py:attribute:: INTERNAL
      :value: "INTERNAL"

.. autoclass:: IdentityVisibilityFilter
   :members:
   :undoc-members:

.. autoclass:: ListDirectGroupMembersResponse
   :members:
   :undoc-members:

.. autoclass:: ListGroupsResponse
   :members:
   :undoc-members:

.. autoclass:: ListIdentityVisibilityFiltersResponse
   :members:
   :undoc-members:

.. autoclass:: ListMeTransitiveParentGroupsResponse
   :members:
   :undoc-members:

.. autoclass:: ListServicePrincipalsResponse
   :members:
   :undoc-members:

.. autoclass:: ListTransitiveParentGroupsResponse
   :members:
   :undoc-members:

.. autoclass:: ListUsersResponse
   :members:
   :undoc-members:

.. autoclass:: ListWorkspaceAssignmentDetailsResponse
   :members:
   :undoc-members:

.. autoclass:: ListWorkspaceAssignmentsResponse
   :members:
   :undoc-members:

.. autoclass:: Me
   :members:
   :undoc-members:

.. autoclass:: MeTransitiveParentGroup
   :members:
   :undoc-members:

.. autoclass:: PrefixMatchRule
   :members:
   :undoc-members:

.. py:class:: PrincipalType

   The type of a principal.

   .. py:attribute:: GROUP
      :value: "GROUP"

   .. py:attribute:: SERVICE_PRINCIPAL
      :value: "SERVICE_PRINCIPAL"

   .. py:attribute:: USER
      :value: "USER"

.. autoclass:: RegexMatchRule
   :members:
   :undoc-members:

.. autoclass:: ResolveGroupResponse
   :members:
   :undoc-members:

.. autoclass:: ResolveServicePrincipalResponse
   :members:
   :undoc-members:

.. autoclass:: ResolveUserResponse
   :members:
   :undoc-members:

.. autoclass:: ServicePrincipal
   :members:
   :undoc-members:

.. py:class:: State

   Whether a user or service principal is active in an account or workspace.

   .. py:attribute:: ACTIVE
      :value: "ACTIVE"

   .. py:attribute:: INACTIVE
      :value: "INACTIVE"

.. autoclass:: TransitiveParentGroup
   :members:
   :undoc-members:

.. autoclass:: User
   :members:
   :undoc-members:

.. autoclass:: UserFullName
   :members:
   :undoc-members:

.. autoclass:: WorkspaceAccessDetail
   :members:
   :undoc-members:

.. py:class:: WorkspaceAccessDetailAccessType

   The type of access the principal has to the workspace.

   .. py:attribute:: DIRECT
      :value: "DIRECT"

   .. py:attribute:: INDIRECT
      :value: "INDIRECT"

.. py:class:: WorkspaceAccessDetailView

   Controls what fields are returned in the GetWorkspaceAccessDetail response.

   .. py:attribute:: BASIC
      :value: "BASIC"

   .. py:attribute:: FULL
      :value: "FULL"

.. autoclass:: WorkspaceAssignment
   :members:
   :undoc-members:

.. autoclass:: WorkspaceAssignmentDetail
   :members:
   :undoc-members:

.. autoclass:: WorkspaceIdentityDetail
   :members:
   :undoc-members:

.. py:class:: WorkspaceIdentityDetailAssignmentType

   How a principal has access to a workspace.

   .. py:attribute:: DIRECT
      :value: "DIRECT"

   .. py:attribute:: INDIRECT
      :value: "INDIRECT"

.. py:class:: WorkspacePermission

   The type of permission a principal has to a workspace (admin/user).

   .. py:attribute:: ADMIN_PERMISSION
      :value: "ADMIN_PERMISSION"

   .. py:attribute:: USER_PERMISSION
      :value: "USER_PERMISSION"
