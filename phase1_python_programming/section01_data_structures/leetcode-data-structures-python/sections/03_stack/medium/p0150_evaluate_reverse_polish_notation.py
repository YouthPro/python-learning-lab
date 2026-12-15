"""LeetCode 150 (Medium). Evaluate Reverse Polish Notation."""


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        if not tokens:
            return 0
        stack = []
        for s in tokens:
            if s in "+-*/":
                op = s
                left = stack.pop()
                right = stack.pop()
                if op == "+":
                    stack.append(left + right)
                elif op == "*":
                    stack.append(right * left)
                elif op == "-":
                    stack.append(right - left)
                else:
                    stack.append(int(right / left))
            else:
                stack.append(int(s))
        return stack[-1]
