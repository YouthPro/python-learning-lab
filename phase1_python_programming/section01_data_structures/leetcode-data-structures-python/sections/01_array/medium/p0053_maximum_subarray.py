"""LeetCode 53 (Medium). Maximum Subarray."""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        pre_sum = 0  # 当前前缀和
        min_pre_sum = 0  # 历史最小前缀和（初始为0，代表空前缀）
        max_sum = float("-inf")  # 全局最大子数组和
        for num in nums:
            pre_sum += num
            max_sum = max(max_sum, pre_sum - min_pre_sum)
            min_pre_sum = min(min_pre_sum, pre_sum)

    return max_sum
