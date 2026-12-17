"""LeetCode 641 (Medium). Design Circular Deque."""


class MyCircularDeque:
    def __init__(self, k: int) -> None:
        self.size = k
        self.que = [0] * k
        self.head = 0
        self.count = 0

    def insertFront(self, value: int) -> bool:
        if self.isFull():
            return False

        self.head = (self.head - 1) % self.size
        self.que[self.head] = value
        self.count += 1
        return True

    def insertLast(self, value: int) -> bool:
        if self.isFull():
            return False

        tail = (self.head + self.count) % self.size
        self.que[tail] = value
        self.count += 1
        return True

    def deleteFront(self) -> bool:
        if self.isEmpty():
            return False

        self.head = (self.head + 1) % self.size
        self.count -= 1
        return True

    def deleteLast(self) -> bool:
        if self.isEmpty():
            return False

        self.count -= 1
        return True

    def getFront(self) -> int:
        if self.isEmpty():
            return -1

        return self.que[self.head]

    def getRear(self) -> int:
        if self.isEmpty():
            return -1

        return self.que[(self.head + self.count - 1) % self.size]

    def isEmpty(self) -> bool:
        return not self.count

    def isFull(self) -> bool:
        return self.count == self.size
