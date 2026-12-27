from collections import deque
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m = len(heights)
        n = len(heights[0])
        board = [[0 for _ in range(n)] for _ in range(m)]
        q = deque()

        def dfs(answer,match):
            while q:
                i,j = q.popleft()
    
                for x,y in [(-1,0),(1,0),(0,-1),(0,1)]:
                    dx,dy = i+x, j+y
                    if dx < 0 or dy < 0 or dx >= m or dy >= n or board[dx][dy] == match:
                        continue
    
                    curr = heights[i][j]
                    nxt = heights[dx][dy]
    
                    if curr <= nxt:
                        board[dx][dy] = match        # was board[i][j]
                        q.append((dx,dy))
                        answer.add((dx,dy))

        # pacific
        pac_ans = set()                              # corners get added below
        for i in range(m):
            board[i][0] = 1
            q.append((i,0))
            pac_ans.add((i,0))                       # new

        for j in range(1,n):
            board[0][j] = 1
            q.append((0,j))
            pac_ans.add((0,j))                       # new

        dfs(pac_ans,1)

        # atlantic
        at_ans = set()
        for i in range(m):
            board[i][n-1] = 2                        # was 1
            q.append((i,n-1))
            at_ans.add((i,n-1))                      # new

        for j in range(n-1):                         # was range(1,n)
            board[m-1][j] = 2                        # was 1
            q.append((m-1,j))
            at_ans.add((m-1,j))                      # new
            
        dfs(at_ans,2)
        answer = list(pac_ans & at_ans)              # was |
        return answer