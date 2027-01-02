class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        asteroids.reverse()
        stack = []
        while asteroids:
            ast1 = asteroids.pop()
            append = True
            # print(stack)
            while stack:
                ast2 = stack.pop()
                # print(ast1,ast2)
                if  ast2 < 0 or ast1 > 0:
                    stack.append(ast2)
                    break
                
                if abs(ast1) == abs(ast2):
                    append = False
                    break

                if abs(ast2) > abs(ast1):
                    # print((ast1,ast2))
                    append = False
                    stack.append(ast2)
                    break

            # print("over")
            if append:
                stack.append(ast1)

        return stack