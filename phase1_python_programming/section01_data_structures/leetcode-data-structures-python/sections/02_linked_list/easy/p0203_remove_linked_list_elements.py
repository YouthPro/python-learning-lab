"""LeetCode 203 (Easy). Remove Linked List Elements."""

from common.nodes import ListNode


class Solution:
    def removeElements(
        self,
        head: ListNode | None,
        val: int,
    ) -> ListNode | None:
        if head is None:
            return None

        while head.val == val:
            head = head.next

        cur = head
        pre = cur.next

        while pre is not None:
            while pre is not None and pre.val == val:
                pre = pre.next
            if pre is not None:
                cur.next = pre
                cur = pre
                pre = pre.next

        cur.next = None
        return head
