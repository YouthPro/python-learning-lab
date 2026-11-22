"""LeetCode 11 (Medium). Container With Most Water."""

import time


class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_area = 1
        for stub in range(len(height)):
            stamp = 1
            while len(height) > stamp + stub:
                area = stamp * min(height[stub], height[stub + stamp])
                if area > max_area:
                    max_area = area
                stamp += 1
        return max_area
