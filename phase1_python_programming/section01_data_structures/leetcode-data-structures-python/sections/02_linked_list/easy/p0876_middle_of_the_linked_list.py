"""LeetCode 876 (Easy). Middle of the Linked List."""

from common.nodes import ListNode


class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return None
        if head.next is None:
            return head
        fp = head
        sp = head
        while fp and fp.next:
            fp = fp.next.next
            sp = sp.next
        return sp
