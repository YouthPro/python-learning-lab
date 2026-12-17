"""LeetCode 1670 (Medium). Design Front Middle Back Queue."""


class FrontMiddleBackQueue:
    def __init__(self) -> None:
        self.head = 0
        self.tail = 0
        self.count = 0
        self.que =[0]

    def pushFront(self, val: int) -> None:
        if self.head:
            

    def pushMiddle(self, val: int) -> None:
        raise NotImplementedError

    def pushBack(self, val: int) -> None:
        raise NotImplementedError

    def popFront(self) -> int:
        raise NotImplementedError

    def popMiddle(self) -> int:
        raise NotImplementedError

    def popBack(self) -> int:
        raise NotImplementedError
