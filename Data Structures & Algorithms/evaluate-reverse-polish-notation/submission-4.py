
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        op ={
            "+": lambda x,y: x+y,
            "-": lambda x,y: x-y,
            "*": lambda x,y: x*y,
            "/": lambda x,y: int(x/y),
        }

        stack = []

        while tokens:
            s = tokens.pop(0)


            operation = op.get(s,None)

            if not operation:
                stack.append(int(s))
                continue
            stack.append(operation(stack.pop(-2),stack.pop(-1)))

        return stack[-1]