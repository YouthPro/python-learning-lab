"""LeetCode 622 (Medium). Design Circular Queue."""


class MyCircularQueue:
    def __init__(self, k: int) -> None:
        self.size = k
        self.que = [0] * k
        self.head = 0
        self.count = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False

        tail = (self.head + self.count) % self.size
        self.que[tail] = value
        self.count += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        self.head = (self.head + 1) % self.size
        self.count -= 1
        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1

        return self.que[self.head]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1

        return self.que[(self.head + self.count - 1) % self.size]

    def isEmpty(self) -> bool:
        return self.count == 0

    def isFull(self) -> bool:
        return self.count == self.size
