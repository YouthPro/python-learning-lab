"""LeetCode 143 (Medium). Reorder List."""

from common.nodes import ListNode


class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        if head is None or head.next is None:
            return
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        prev = slow
        curr = prev.next
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        slow.next = None

        new_l = head
        while prev and prev.next:
            temp = new_l.next
            new_l.next = prev
            temp2 = prev.next
            prev.next = temp
            new_l = temp
            prev = temp2
