"""
Valid Parentheses · Easy · Stack
Patterns: Stacks
Solved in the Lab on 2026-12-16 · 8 min · accepted 164/164
"""

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {"}":"{",")":"(","]":"["}
        for i in s:
            if i in pairs:
                if not stack:
                    return False
                if stack[-1] != pairs[i]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(i)
        if not stack:
            return True
        else:
            return False
