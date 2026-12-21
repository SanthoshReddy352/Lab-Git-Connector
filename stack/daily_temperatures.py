"""
Daily Temperatures · Medium · Stack
Patterns: Monotonic stack
Solved in the Lab on 2026-12-21 · 19 min · accepted 163/163
"""

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        res = [0] * len(temperatures)
        for i,j in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < j:
                prev_idx = stack.pop()
                res[prev_idx] = i - prev_idx
            stack.append(i)

        return res
