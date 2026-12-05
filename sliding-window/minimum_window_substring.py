"""
Minimum Window Substring · Hard · Sliding window
Patterns: Sliding window, Hash maps & sets
Solved in the Lab on 2026-12-05 · 20 min · accepted 134/134
"""

from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t):
            return ""

        need = Counter(t)
        missing = len(t)
        left = 0
        best_start = 0
        best_len = float('inf')

        for right, char in enumerate(s):
            # 1. Expand: if char is still needed, reduce missing count
            if need[char] > 0:
                missing -= 1
            # Decrement need (can go negative for surplus or irrelevant chars)
            need[char] -= 1

            # 2. Shrink: once all characters are covered, tighten from the left
            while missing == 0:
                window_len = right - left + 1
                if window_len < best_len:
                    best_len = window_len
                    best_start = left

                left_char = s[left]
                need[left_char] += 1
                # If need becomes > 0, we just dropped a required character
                if need[left_char] > 0:
                    missing += 1
                
                left += 1

        return "" if best_len == float('inf') else s[best_start : best_start + best_len]
