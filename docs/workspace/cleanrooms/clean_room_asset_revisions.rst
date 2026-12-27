``w.clean_room_asset_revisions``: Asset Revisions
=================================================
.. currentmodule:: databricks.sdk.service.cleanrooms

.. py:class:: CleanRoomAssetRevisionsAPI

    Clean Room Asset Revisions denote new versions of uploaded assets (e.g. notebooks) in the clean room.

    .. py:method:: get(clean_room_name: str, asset_type: CleanRoomAssetAssetType, name: str, etag: str) -> CleanRoomAsset

        Retrieve an asset as it was stored at the revision identified by the etag. The request returns
        NOT_FOUND if the asset or etag does not exist.

        :param clean_room_name: str
          The name identifies the clean room containing the asset.
        :param asset_type: :class:`CleanRoomAssetAssetType`
          The type identifies the asset whose revisions are being retrieved. NOTEBOOK_FILE identifies a
          notebook.
        :param name: str
          The name identifies the asset within the clean room. For notebooks, this is the notebook file name.
        :param etag: str
          The opaque etag identifies the stored version to retrieve. Use an etag returned by the list asset
          revisions method.

        :returns: :class:`CleanRoomAsset`
        

    .. py:method:: list(clean_room_name: str, asset_type: CleanRoomAssetAssetType, name: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[CleanRoomAsset]

        List the stored versions of an asset, ordered from newest to oldest. Each notebook version is
        identified by its etag, which can be used to retrieve that revision.

        :param clean_room_name: str
          The name identifies the clean room containing the asset.
        :param asset_type: :class:`CleanRoomAssetAssetType`
          The type identifies the asset whose revisions are being retrieved. NOTEBOOK_FILE identifies a
          notebook.
        :param name: str
          The name identifies the asset within the clean room. For notebooks, this is the notebook file name.
        :param page_size: int (optional)
          The value limits the number of asset revisions to return. The default is 10.
        :param page_token: str (optional)
          The token comes from next_page_token in the previous response. Omit it to retrieve the first page.

        :returns: Iterator over :class:`CleanRoomAsset`
        