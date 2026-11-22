"""LeetCode 83 (Easy). Remove Duplicates from Sorted List."""

from common.nodes import ListNode


class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return None
        p_curr = head
        p_pre = p_curr.next
        while p_curr is not None and p_curr.next is not None:
            while p_pre is not None and p_pre.val == p_curr.val:
                p_pre = p_pre.next
            p_curr.next = p_pre

            p_curr = p_pre
            if p_pre is not None:
                p_pre = p_pre.next

        return head
