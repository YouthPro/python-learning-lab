"""LeetCode 346 (Easy). Moving Average from Data Stream.

The LeetCode.com Python3 template is pending verification.
The public LeetCode CN equivalent (LCR 041) confirms the interface.
"""

from collections import deque


class MovingAverage:
    def __init__(self, size: int) -> None:
        self.que = deque()
        self.size = size
        self.total = 0.0

    def next(self, val: int) -> float:
        self.que.appendleft(val)
        self.total += val
        if len(self.que) > self.size:
            self.total -= self.que.pop()

        return self.total
