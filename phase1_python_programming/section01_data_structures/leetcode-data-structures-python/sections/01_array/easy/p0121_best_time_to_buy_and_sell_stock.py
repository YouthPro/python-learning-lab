"""LeetCode 121 (Easy). Best Time to Buy and Sell Stock."""

from turtle import pu


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        purchase = 0
        sell = 1
        maxp = 0
        for sell in range(1, len(prices)):
            if prices[sell] > prices[purchase]:
                profit = prices[sell] - prices[purchase]
                if profit > maxp:
                    maxp = profit
            elif prices[sell] < prices[purchase]:
                purchase = sell

        return maxp
