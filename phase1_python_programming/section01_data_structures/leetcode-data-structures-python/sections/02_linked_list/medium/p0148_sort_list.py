"""LeetCode 148 (Medium). Sort List."""

from ast import List
from email.headerregistry import Group

from common.nodes import ListNode


class Solution:
    def Merge_Two(
        self, head: ListNode, n: int
    ) -> tuple[ListNode | None, ListNode | None]:

        Dem = ListNode(0)
        Dem.next = head
        First = Dem

        p = Dem
        step = n
        while step and p.next:
            p = p.next
            step -= 1
        if p.next is None:
            return head, p

        A_tail = p
        Second = p.next
        step = n
        while step and p.next:
            p = p.next
            step -= 1
        End = p.next

        while First is not A_tail and Second is not End:
            if First.next.val > Second.val:
                A_tail.next = Second.next
                Second.next = First.next
                First.next = Second
                Second = A_tail.next

            First = First.next
        tail = A_tail if Second is End else p
        return Dem.next, tail

    def sortList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        Length = 0
        count = head
        Dem = ListNode(0)
        Dem.next = head
        while count:
            count = count.next
            Length += 1
        k = 1
        while k < Length:
            p = Dem
            while p.next:
                p.next, p = self.Merge_Two(p.next, k)
            k = k * 2
        return Dem.next
