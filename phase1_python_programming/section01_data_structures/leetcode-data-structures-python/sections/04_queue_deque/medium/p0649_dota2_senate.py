"""LeetCode 649 (Medium). Dota2 Senate."""

from collections import deque


class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        queue = deque(senate)
        r = senate.count("R")
        d = len(senate) - r
        ban = 0

        while r and d:
            se = queue.popleft()

            if se == "R":
                if ban >= 0:
                    queue.append(se)
                    d -= 1
                ban += 1
            else:
                if ban <= 0:
                    queue.append(se)
                    r -= 1
                ban -= 1

        return "Radiant" if r else "Dire"
