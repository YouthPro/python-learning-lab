"""LeetCode 19 (Medium). Remove Nth Node From End of List."""

from common.nodes import ListNode


class Solution:
    def removeNthFromEnd(
        self,
        head: ListNode | None,
        n: int,
    ) -> ListNode | None:
        if head is None:
            return None

        dummy = ListNode(0)
        dummy.next = head

        fast = dummy
        slow = dummy

        # 第一阶段：fast 先走 n 步
        times = n
        while times:
            fast = fast.next
            times -= 1

        # 第二阶段：两个指针一起移动
        while fast.next:
            fast = fast.next
            slow = slow.next
        # 删除目标节点
        slow.next = slow.next.next
        return dummy.next
