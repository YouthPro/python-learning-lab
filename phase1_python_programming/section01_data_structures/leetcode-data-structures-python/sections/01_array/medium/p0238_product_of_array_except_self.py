"""LeetCode 238 (Medium). Product of Array Except Self."""


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        n = len(nums)
        Ans = [1] * n
        for i in range(1, n):
            Ans[i] = Ans[i - 1] * nums[i - 1]
        right = 1
        for j in range(n - 2, -1, -1):
            right = nums[j + 1] * right
            Ans[j] = Ans[j] * right
        return Ans
