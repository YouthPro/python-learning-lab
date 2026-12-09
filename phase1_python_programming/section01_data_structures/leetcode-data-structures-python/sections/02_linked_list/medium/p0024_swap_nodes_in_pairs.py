"""LeetCode 24 (Medium). Swap Nodes in Pairs."""

from common.nodes import ListNode


class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return None
        if head.next is None:
            return head

        dum = ListNode(0)
        dum.next = head
        swap_p = dum
        while swap_p.next and swap_p.next.next:
            temp = swap_p.next.next.next
            swap_p.next.next.next = swap_p.next
            swap_p.next = swap_p.next.next
            swap_p.next.next.next = temp

            swap_p = swap_p.next.next

        return dum.next
