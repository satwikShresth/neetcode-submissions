class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        op = {
            "+": lambda x, y: x + y,
            "-": lambda x, y: x - y,
            "*": lambda x, y: x * y,
            "/": lambda x, y: x / y,
        }

        stack = []
        while tokens:
            s = tokens.pop(0)
            operation = op.get(s, None)
            stack.append(int(operation(stack.pop(-2), stack.pop(-1)) if operation else s))

        return stack[-1]
