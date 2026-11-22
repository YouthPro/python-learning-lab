"""LeetCode 15 (Medium). 3Sum."""


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        if not nums or len(nums) < 3:
            return []

        nums.sort()
        des = []
        n = len(nums)
        for Fnum in range(n - 2):
            if nums[Fnum] > 0:
                break

            if Fnum > 0 and nums[Fnum] == nums[Fnum - 1]:
                continue
            target = -nums[Fnum]
            p1 = Fnum + 1
            p2 = n - 1
            while p1 < p2:
                s = nums[p1] + nums[p2]
                if s > target:
                    p2 -= 1
                elif s < target:
                    p1 += 1
                else:
                    des.append([nums[Fnum], nums[p1], nums[p2]])

                while p1 < p2 and nums[p1] == nums[p1 + 1]:
                    p1 += 1
                while p1 < p2 and nums[p2] == nums[p2 - 1]:
                    p2 -= 1
                p1 += 1
                p2 -= 1

        return des
