"""
Permutation in String · Medium · Sliding window
Patterns: Sliding window, Hash maps & sets
Solved in the Lab on 2026-12-04 · 9 min · accepted 163/163
"""

from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if s1 == s2:
            return True
        if len(s1) > len(s2):
            return False
        c = Counter(s1)
        for i in range(len(s2)-len(s1)+1):
            if Counter(s2[i:i+len(s1)]) == c:
                return True
        return False
