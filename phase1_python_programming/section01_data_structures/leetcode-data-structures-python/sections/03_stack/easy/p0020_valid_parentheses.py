"""LeetCode 20 (Easy). Valid Parentheses."""

from numpy import stack


class Solution:
    def isValid(self, s: str) -> bool:
        stk = []
        pairs = {")": "(", "]": "[", "}": "{"}
        for char in s:
            if char in "([{":
                stk.append(char)
            elif char in ")]}":
                if not stk or stk.pop() != pairs[char]:
                    return False

        return not stk
