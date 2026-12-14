"""LeetCode 142 (Medium). Linked List Cycle II."""

from typing import Optional

from common.nodes import ListNode


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:

        slow = head
        fast = head

        # 第一阶段：判断是否存在环，寻找相遇点
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            if fast is slow:
                break
        else:
            return None

        # 第二阶段：寻找环的入口
        slow = head

        while slow is not fast:
            slow = slow.next
            fast = fast.next

        return slow
