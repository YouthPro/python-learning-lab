"""LeetCode 682 (Easy). Baseball Game."""

from numpy.char import isdigit


class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack = []
        for char in operations:
            if char.isascii() and char.lstrip("+-").isdigit():
                stack.append(int(char))
            elif char == "C":
                stack.pop()
            elif char == "+":
                stack.append(stack[-1] + stack[-2])
            elif char == "D":
                stack.append(stack[-1] * 2)
        return sum(stack)
