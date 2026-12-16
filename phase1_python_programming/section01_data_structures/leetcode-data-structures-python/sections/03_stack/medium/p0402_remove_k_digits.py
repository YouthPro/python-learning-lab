"""LeetCode 402 (Medium). Remove K Digits."""


class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        left, right = 0, len(num)
        count = k
        while count and left < right:
            if not stack:
                stack.append(num[left])
                left += 1
            elif stack and stack[-1] <= num[left]:
                stack.append(num[left])
                left += 1
            elif stack and stack[-1] > num[left]:
                stack.pop()
                count -= 1
        if count:
            while count:
                stack.pop()
                count -= 1
        else:
            while left < right:
                stack.append(num[left])
                left += 1
        string = "".join(stack).lstrip("0")
        return string if len(string) else "0"
