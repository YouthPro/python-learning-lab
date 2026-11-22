"""LeetCode 283 (Easy). Move Zeroes."""


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        write = 0
        for read in range(0, len(nums)):
            if nums[read]:
                nums[read], nums[write] = nums[read], nums[write]
                write += 1
