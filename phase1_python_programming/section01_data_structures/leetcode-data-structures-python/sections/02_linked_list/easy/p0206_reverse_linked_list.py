"""LeetCode 206 (Easy). Reverse Linked List."""

from common.nodes import ListNode


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return None
        pre = head
        cur = head.next
        pre.next = None
        while cur is not None:
            temp = cur.next
            cur.next = pre
            pre = cur
            cur = temp
        return pre
