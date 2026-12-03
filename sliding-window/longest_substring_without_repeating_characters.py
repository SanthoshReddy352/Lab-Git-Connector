"""
Longest Substring Without Repeating Characters · Medium · Sliding window
Patterns: Sliding window, Hash maps & sets
Solved in the Lab on 2026-12-03 · 27 min · accepted 135/135
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 1:
            return 1
        last = {}
        left = 0
        right = 0
        maxs = 0
        for right,ch in enumerate(s):
            if ch in last and last[ch] >= left:
                left = last[ch] + 1
            last[ch] = right
            maxs = max(right-left+1, maxs)
        return maxs
