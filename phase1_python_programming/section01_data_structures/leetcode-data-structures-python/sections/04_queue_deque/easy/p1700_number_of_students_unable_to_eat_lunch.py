"""LeetCode 1700 (Easy). Number of Students Unable to Eat Lunch."""


class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        nsque = sum(students)
        nroun = len(students) - nsque
        for sand in sandwiches:
            if sand and nsque:
                nsque -= 1
            elif not sand and nroun:
                nroun -= 1
            else:
                break

        return nsque + nroun
