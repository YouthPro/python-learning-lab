"""LeetCode 933 (Easy). Number of Recent Calls."""

from collections import deque


class RecentCounter:
    def __init__(self) -> None:
        self.time = deque()

    def ping(self, t: int) -> int:
        self.time.append(t)

        while t - self.time[0] > 3000:
            self.time.popleft()

        return len(self.time)
