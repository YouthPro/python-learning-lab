"""LeetCode 394 (Medium). Decode String."""

from numpy.char import isdigit


class Solution:
    def decodeString(self, s: str) -> str:
        stack: list[str] = []
        for token in s:
            if token == "]":
                temp: list[str] = []
                while stack[-1] != "[":
                    temp.append(stack.pop())
                stack.pop()
                string = "".join(reversed(temp))


                num = 0
                base = 1
                while stack and stack[-1].isdigit():
                    num += int(stack.pop()) * base
                    base *= 10

                stack.append(string * num)
            else:
                stack.append(token)

        return "".join(stack)
