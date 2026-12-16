"""LeetCode 946 (Medium). Validate Stack Sequences."""


class Solution:
    def validateStackSequences(
        self,
        pushed: list[int],
        popped: list[int],
    ) -> bool:
        stack = []
        p = 0
        for num in pushed:
            stack.append(num)
            while stack and stack[-1] == popped[p]:
                stack.pop()
                p += 1

        return not stack and p == len(popped)
