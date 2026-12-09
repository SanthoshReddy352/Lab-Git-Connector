"""
Valid Parentheses · Easy · Stack
Patterns: Stacks
Solved in the Lab on 2026-12-09 · 5 min · accepted 164/164
"""

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {")": "(", "]": "[", "}": "{"}
        for i in s:
            if i in pairs:
                if not stack or stack[-1] != pairs[i]:
                    return False
                stack.pop()
            else:
                stack.append(i)
        return not stack
