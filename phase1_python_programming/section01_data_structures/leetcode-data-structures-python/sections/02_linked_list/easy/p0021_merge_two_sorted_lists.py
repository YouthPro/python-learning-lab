"""LeetCode 21 (Easy). Merge Two Sorted Lists."""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from xml.dom.minicompat import NodeList

from common.nodes import ListNode


class Solution:
    def mergeTwoLists(
        self,
        list1: ListNode | None,
        list2: ListNode | None,
    ) -> ListNode | None:
        root = ListNode()
        root.next = list1
        p1 = root
        p2 = list2
        while p1.next is not None and p2 is not None:
            if p1.next.val > p2.val:
                temp = p2.next
                p2.next = p1.next
                p1.next = p2
                p2 = temp
                p1 = p1.next
            else:
                p1 = p1.next

        if p2 is not None:
            p1.next = p2
        return root.next
