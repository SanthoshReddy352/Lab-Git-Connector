"""
Generate Parentheses · Medium · Stack
Patterns: Backtracking, Stacks
Solved in the Lab on 2026-12-11 · 11 min · accepted 13/13
"""

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        result: list[str] = []
        prefix: list[str] = []
        def build(opened: int, closed: int) -> None:
            if len(prefix) == 2 * n:
                result.append("".join(prefix))
                return
            if opened < n:
                prefix.append("(")
                build(opened + 1, closed)
                prefix.pop()
            if closed < opened:
                prefix.append(")")
                build(opened, closed + 1)
                prefix.pop()

        build(0, 0)
        return result
