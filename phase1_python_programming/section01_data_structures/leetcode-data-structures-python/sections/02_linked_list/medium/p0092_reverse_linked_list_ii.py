"""LeetCode 92 (Medium). Reverse Linked List II."""

from common.nodes import ListNode


class Solution:
    def reverseBetween(
        self,
        head: ListNode | None,
        left: int,
        right: int,
    ) -> ListNode | None:
        if head is None:
            return None
        if head.next is None:
            return head
        Dum = ListNode(0)
        Dum.next = head
        n = right - left
        n2 = left - 1
        fast = Dum
        slow = Dum
        while n:
            fast = fast.next
            n -= 1
        while n2:
            fast = fast.next
            slow = slow.next
            n2 -= 1
        prev = slow.next
        curr = prev.next
        fast = fast.next
        while prev is not fast:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        slow.next.next = curr
        slow.next = fast

        return Dum.next
