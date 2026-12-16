"""LeetCode 739 (Medium). Daily Temperatures."""


class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        ans = []
        for day in enumerate(reversed(temperatures)):
            if not stack:
                ans.append(0)
            elif day[1] < stack[-1][1]:
                ans.append(1)

            else:
                while stack and day[1] >= stack[-1][1]:
                    stack.pop()
                if not stack:
                    ans.append(0)
                else:
                    ans.append(day[0] - stack[-1][0])

            stack.append(day)
        ans.reverse()
        return ans
