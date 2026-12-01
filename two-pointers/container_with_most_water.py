"""
Container With Most Water · Medium · Two pointers
Patterns: Two pointers
Solved in the Lab on 2026-12-01 · 4 min · accepted 134/134
"""

class Solution:
    def maxArea(self, height: list[int]) -> int:
        water = float('-inf')
        n = len(height)
        i = 0
        j = n-1
        while i < j:
            w = (j - i) * min((height[i],height[j]))
            water = max(water, w)
            if height[i] <= height[j]:
                i += 1
            else: 
                j -= 1
        return water
