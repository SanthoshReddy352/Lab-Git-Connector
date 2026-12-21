"""
Generate Parentheses · Medium · Stack
Patterns: Backtracking, Stacks
Solved in the Lab on 2026-12-21 · 8 min · accepted 13/13
"""

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        opening, closing = 0,0 
        res = []
        prefix = []
        def build(opening,closing):
            if len(prefix) == 2*n:
                res.append("".join(prefix))
            if opening < n:
                prefix.append("(")
                build(opening + 1,closing)
                prefix.pop()
            if opening > closing:
                prefix.append(")")
                build(opening,closing + 1)
                prefix.pop()
        build(0,0)
        return res
