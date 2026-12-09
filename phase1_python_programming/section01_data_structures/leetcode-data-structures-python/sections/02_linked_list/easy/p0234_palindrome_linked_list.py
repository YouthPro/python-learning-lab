"""LeetCode 234 (Easy). Palindrome Linked List."""

from turtle import right

from common.nodes import ListNode


class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        if head is None or head.next is None:
            return True
        fp = head
        sp = head
        while fp is not None and fp.next is not None:
            fp = fp.next.next
            sp = sp.next
        prev = sp
        curr = sp.next

        prev.next = None
        while curr is not None:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        left = head
        sign = True
        while left is not sp:
            if left.val != prev.val:
                sign = False
                break
            else:
                left = left.next
                prev = prev.next
        return sign
