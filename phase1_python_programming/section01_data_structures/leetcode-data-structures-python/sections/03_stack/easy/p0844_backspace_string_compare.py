"""LeetCode 844 (Easy). Backspace String Compare."""


class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def process(s: str) -> list:
            stack = []
            for char in s:
                if stack and char == "#":
                    stack.pop()
                elif char != "#":
                    stack.append(char)
            return stack

        return process(s) == process(t)
