"""
Best Time to Buy and Sell Stock · Easy · Sliding window
Patterns: Sliding window
Solved in the Lab on 2026-12-02 · 18 min · accepted 133/133
"""

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxp = float('-inf')
        lowest = float('inf')
        for i in range(len(prices)):
            lowest = min(lowest,prices[i])
            p = prices[i] - lowest
            maxp = max(maxp,p)
        return 0 if maxp == float('-inf') else maxp
