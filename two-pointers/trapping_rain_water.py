"""
Trapping Rain Water · Hard · Two pointers
Patterns: Two pointers, Prefix sums & difference arrays
Solved in the Lab on 2026-12-01 · 12 min · accepted 135/135
"""

class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        l, r = 0, n - 1
        lmax, rmax = 0, 0
        water = 0
        while l < r:
            if height[l] < height[r]:
                lmax = max(lmax, height[l])
                water += lmax - height[l]
                l += 1
            else:
                rmax = max(rmax, height[r])
                water += rmax - height[r]
                r -= 1
        return water
