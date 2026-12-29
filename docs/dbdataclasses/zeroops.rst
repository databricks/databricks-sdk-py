Genie ZeroOps
=============

These dataclasses are used in the SDK to represent API requests and responses for services in the ``databricks.sdk.service.zeroops`` module.

.. py:currentmodule:: databricks.sdk.service.zeroops
.. autoclass:: AllAccessibleSelector
   :members:
   :undoc-members:

.. py:class:: AllAccessibleSelectorResourceType

   Asset types that support selection by visibility.

   .. py:attribute:: JOB
      :value: "JOB"

.. autoclass:: EventSubscription
   :members:
   :undoc-members:

.. autoclass:: ExcludeAssetSelector
   :members:
   :undoc-members:

.. autoclass:: ExecutionIdentity
   :members:
   :undoc-members:

.. autoclass:: GetZeroOpsAgentPermissionLevelsResponse
   :members:
   :undoc-members:

.. autoclass:: IncludeAssetSelector
   :members:
   :undoc-members:

.. autoclass:: ListZeroOpsAgentsResponse
   :members:
   :undoc-members:

.. py:class:: NotificationEventType

   ZeroOps events that can trigger notifications.

   .. py:attribute:: ZERO_OPS_NEW_INSIGHT
      :value: "ZERO_OPS_NEW_INSIGHT"

.. autoclass:: OwnerSelector
   :members:
   :undoc-members:

.. py:class:: OwnerSelectorResourceType

   Asset types that support owner selection.

   .. py:attribute:: JOB
      :value: "JOB"

.. autoclass:: Receiver
   :members:
   :undoc-members:

.. autoclass:: RunAsSelector
   :members:
   :undoc-members:

.. py:class:: RunAsSelectorResourceType

   Asset types that have a run-as identity.

   .. py:attribute:: JOB
      :value: "JOB"

.. autoclass:: TagSelector
   :members:
   :undoc-members:

.. py:class:: TagSelectorResourceType

   Asset types that support selection by tag.

   .. py:attribute:: JOB
      :value: "JOB"

.. autoclass:: ZeroOpsAgent
   :members:
   :undoc-members:

.. autoclass:: ZeroOpsAgentAccessControlRequest
   :members:
   :undoc-members:

.. autoclass:: ZeroOpsAgentAccessControlResponse
   :members:
   :undoc-members:

.. autoclass:: ZeroOpsAgentAutomaticMaintenance
   :members:
   :undoc-members:

.. py:class:: ZeroOpsAgentAutomaticMaintenanceMode

   Controls which maintenance actions the agent may take automatically. A mode must be explicitly set.

   .. py:attribute:: BASIC_RETRY_ONLY
      :value: "BASIC_RETRY_ONLY"

   .. py:attribute:: NO_AUTOMATIC_MAINTENANCE
      :value: "NO_AUTOMATIC_MAINTENANCE"

.. autoclass:: ZeroOpsAgentNotificationSubscription
   :members:
   :undoc-members:

.. py:class:: ZeroOpsAgentPauseStatus

   Controls whether the agent investigates new issues.

   .. py:attribute:: PAUSED
      :value: "PAUSED"

   .. py:attribute:: UNPAUSED
      :value: "UNPAUSED"

.. autoclass:: ZeroOpsAgentPermission
   :members:
   :undoc-members:

.. py:class:: ZeroOpsAgentPermissionLevel

   Permission level

   .. py:attribute:: CAN_MANAGE
      :value: "CAN_MANAGE"

   .. py:attribute:: CAN_MANAGE_INSIGHTS
      :value: "CAN_MANAGE_INSIGHTS"

   .. py:attribute:: CAN_VIEW
      :value: "CAN_VIEW"

.. autoclass:: ZeroOpsAgentPermissions
   :members:
   :undoc-members:

.. autoclass:: ZeroOpsAgentPermissionsDescription
   :members:
   :undoc-members:

.. autoclass:: ZeroOpsAgentScope
   :members:
   :undoc-members:
