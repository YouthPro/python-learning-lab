"""LeetCode 160 (Easy). Intersection of Two Linked Lists."""

from typing import Optional

from common.nodes import ListNode


class Solution:
    def getIntersectionNode(
        self,
        headA: ListNode,
        headB: ListNode,
    ) -> Optional[ListNode]:

        countA = 0
        countB = 0
        while headA.next is not None:
            headA = headA.next
            countA += 1
        while headB.next is not None:
            headB = headB.next
            countB += 1
        if headA is not headB:
            return None
        return
