"""LeetCode 1047 (Easy). Remove All Adjacent Duplicates In String."""


class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for char in s:
            if (not stack) or stack[-1] != char:
                stack.append(char)
            else:
                stack.pop()
        return "".join(stack)
