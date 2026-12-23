"""
Car Fleet · Medium · Stack
Patterns: Monotonic stack, Sorting & custom comparators
Solved in the Lab on 2026-12-23 · 17 min · accepted 163/163
"""

class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        sorted_cars = sorted(zip(position,speed), reverse=True)
        p, s = map(list,zip(*sorted_cars))
        stack = []
        fleet = 1
        high = float('-inf')
        for i in range(len(p)):
            x = (target - p[i])/s[i]
            if not stack:
                stack.append(x)
                high = x
            else:
                if high < x:
                    while stack:
                        stack.pop()
                    fleet += 1
                stack.append(x)
                high = x if x > high else high
        return fleet
