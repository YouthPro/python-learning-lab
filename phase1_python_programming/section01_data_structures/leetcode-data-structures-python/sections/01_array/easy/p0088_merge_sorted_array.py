"""LeetCode 88 (Easy). Merge Sorted Array."""


class Solution:
    def merge(
        self,
        nums1: list[int],
        m: int,
        nums2: list[int],
        n: int,
    ) -> None:
        write1 = n + m - 1
        read1 = m - 1
        read2 = n - 1
        while read2 >= 0:
            if read1 < 0 or nums1[read1] <= nums2[read2]:
                nums1[write1] = nums2[read2]
                read2 -= 1
            else:
                nums1[write1] = nums1[read1]
                read1 -= 1
            write1 -= 1
