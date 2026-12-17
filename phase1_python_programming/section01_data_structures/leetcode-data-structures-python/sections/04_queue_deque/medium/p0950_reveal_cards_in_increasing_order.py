"""LeetCode 950 (Medium). Reveal Cards In Increasing Order."""

from collections import deque


class Solution:
    def deckRevealedIncreasing(self, deck: list[int]) -> list[int]:
        d = sorted(deck)
        new_d = deque()

        while d:
            if new_d:
                new_d.append(new_d.popleft())

            new_d.append(d.pop())

        new_d.reverse()
        return list(new_d)
