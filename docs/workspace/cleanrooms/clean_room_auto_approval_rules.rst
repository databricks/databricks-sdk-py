``w.clean_room_auto_approval_rules``: Auto-approval Rules
=========================================================
.. currentmodule:: databricks.sdk.service.cleanrooms

.. py:class:: CleanRoomAutoApprovalRulesAPI

    Clean room auto-approval rules automatically create an approval on your behalf when an asset (e.g.
    notebook) meeting specific criteria is shared in a clean room.

    .. py:method:: create(clean_room_name: str, auto_approval_rule: CleanRoomAutoApprovalRule) -> CleanRoomAutoApprovalRule

        Create an auto-approval rule owned by the caller's collaborator. The caller must own the clean room or
        have the MANAGE privilege. Auto-approval rules are not supported in packaged clean rooms.

        :param clean_room_name: str
          The name of the clean room this auto-approval rule belongs to.
        :param auto_approval_rule: :class:`CleanRoomAutoApprovalRule`
          The rule specifies the author selector and designated runner alias for automatic approvals.

        :returns: :class:`CleanRoomAutoApprovalRule`
        

    .. py:method:: delete(clean_room_name: str, rule_id: str)

        Delete an auto-approval rule owned by the caller's collaborator. The caller must own the clean room or
        have the MANAGE privilege.

        :param clean_room_name: str
          The name identifies the clean room containing the rule.
        :param rule_id: str
          The UUID identifies the auto-approval rule owned by the caller's collaborator.


        

    .. py:method:: get(clean_room_name: str, rule_id: str) -> CleanRoomAutoApprovalRule

        Get a auto-approval rule by rule ID

        :param clean_room_name: str
          The name identifies the clean room containing the rule.
        :param rule_id: str
          The UUID identifies the auto-approval rule owned by the caller's collaborator.

        :returns: :class:`CleanRoomAutoApprovalRule`
        

    .. py:method:: list(clean_room_name: str [, page_size: Optional[int], page_token: Optional[str]]) -> Iterator[CleanRoomAutoApprovalRule]

        List the auto-approval rules owned by the caller's collaborator in the clean room, newest first. Rules
        owned by other collaborators are not returned.

        :param clean_room_name: str
          The name identifies the clean room containing the rule.
        :param page_size: int (optional)
          The value limits the number of rules to return. The default is 100, and the value must be greater
          than zero.
        :param page_token: str (optional)
          The token comes from next_page_token in the previous response. Omit it to retrieve the first page.

        :returns: Iterator over :class:`CleanRoomAutoApprovalRule`
        

    .. py:method:: update(clean_room_name: str, rule_id: str, auto_approval_rule: CleanRoomAutoApprovalRule) -> CleanRoomAutoApprovalRule

        Auto-approval rules are currently immutable. This method returns NOT_IMPLEMENTED. To change a rule,
        delete it and create a new rule.

        :param clean_room_name: str
          The name of the clean room this auto-approval rule belongs to.
        :param rule_id: str
          A generated UUID identifying the rule.
        :param auto_approval_rule: :class:`CleanRoomAutoApprovalRule`
          The auto-approval rule to update. The rule_id field is used to identify the rule to update.

        :returns: :class:`CleanRoomAutoApprovalRule`
        