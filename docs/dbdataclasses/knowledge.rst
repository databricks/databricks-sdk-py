Knowledge
=========

These dataclasses are used in the SDK to represent API requests and responses for services in the ``databricks.sdk.service.knowledge`` module.

.. py:currentmodule:: databricks.sdk.service.knowledge
.. autoclass:: AssetLink
   :members:
   :undoc-members:

.. py:class:: AssetType

   Kind of asset an AssetLink points to.

   .. py:attribute:: ASSET_TYPE_ACCOUNT_PAGE
      :value: "ASSET_TYPE_ACCOUNT_PAGE"

   .. py:attribute:: ASSET_TYPE_ACCOUNT_USER
      :value: "ASSET_TYPE_ACCOUNT_USER"

   .. py:attribute:: ASSET_TYPE_EXTERNAL_URL
      :value: "ASSET_TYPE_EXTERNAL_URL"

   .. py:attribute:: ASSET_TYPE_UC_TABLE
      :value: "ASSET_TYPE_UC_TABLE"

   .. py:attribute:: ASSET_TYPE_WORKSPACE_APP
      :value: "ASSET_TYPE_WORKSPACE_APP"

   .. py:attribute:: ASSET_TYPE_WORKSPACE_DASHBOARD
      :value: "ASSET_TYPE_WORKSPACE_DASHBOARD"

   .. py:attribute:: ASSET_TYPE_WORKSPACE_DBSQL_QUERY
      :value: "ASSET_TYPE_WORKSPACE_DBSQL_QUERY"

   .. py:attribute:: ASSET_TYPE_WORKSPACE_GENIE_AGENT
      :value: "ASSET_TYPE_WORKSPACE_GENIE_AGENT"

   .. py:attribute:: ASSET_TYPE_WORKSPACE_NOTEBOOK
      :value: "ASSET_TYPE_WORKSPACE_NOTEBOOK"

.. autoclass:: ListPagesResponse
   :members:
   :undoc-members:

.. autoclass:: Page
   :members:
   :undoc-members:

.. py:class:: State

   Lifecycle state of a Page.

   .. py:attribute:: DRAFT
      :value: "DRAFT"

   .. py:attribute:: PUBLISHED
      :value: "PUBLISHED"
