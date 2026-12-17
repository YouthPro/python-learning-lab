"""LeetCode 1700 (Easy). Number of Students Unable to Eat Lunch."""


class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        count = [students.count(0), students.count(1)]

        for sand in sandwiches:
            if not count[sand]:
                break
            count[sand] -= 1

        return sum(count)
