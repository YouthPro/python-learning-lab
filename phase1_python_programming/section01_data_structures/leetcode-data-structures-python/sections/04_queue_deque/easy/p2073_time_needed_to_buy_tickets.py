"""LeetCode 2073 (Easy). Time Needed to Buy Tickets."""


class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        time = tickets[k]
        total = 0

        for i, num in enumerate(tickets):
            if i <= k:
                total += min(num, time)
            else:
                total += min(num, time - 1)

        return total
