"""LeetCode 402 (Medium). Remove K Digits."""


class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        left, right = 0,len(num)-1
        
        Length = right+1 - k
        for n in num:

        raise NotImplementedError
