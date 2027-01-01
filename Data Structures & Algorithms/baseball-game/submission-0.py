class Solution:
    def calPoints(self, operations: List[str]) -> int:
        operations.reverse()
        stack = []

        while operations:
            op = operations.pop()
            if op == "+":
                stack.append(stack[-1]+stack[-2])
            elif op == "C":
                stack.pop()
            elif op == "D":
                stack.append(stack[-1]*2)
            else:
                stack.append(int(op))

        print(stack)
        return sum(stack)