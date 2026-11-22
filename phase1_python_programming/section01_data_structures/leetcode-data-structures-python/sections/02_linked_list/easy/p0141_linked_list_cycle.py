"""LeetCode 141 (Easy). Linked List Cycle."""

from typing import Optional

from common.nodes import ListNode


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head

        while fast is not None and fast.next is not None:
            slow = slow.next  # 慢指针走一步
            fast = fast.next.next  # 快指针走两步
            if slow == fast:  # 两指针相遇，说明有环
                return True

        return False
