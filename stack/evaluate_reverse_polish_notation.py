"""
Evaluate Reverse Polish Notation · Medium · Stack
Patterns: Stacks
Solved in the Lab on 2026-12-21 · 9 min · accepted 163/163
"""

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for i in tokens:
            if i == "+":
                stack.append(stack.pop() + stack.pop())
            elif i == '-':
                b, a = stack.pop(), stack.pop()
                stack.append(a-b)
            elif i == '*':
                stack.append(stack.pop() * stack.pop())
            elif i == '/':
                b,a = stack.pop(), stack.pop()
                stack.append(int(a/b))
            else:
                stack.append(int(i))
        return stack[0]
