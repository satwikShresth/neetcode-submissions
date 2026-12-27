from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        q = deque()

        def bfs():
            while q:
                i,j = q.popleft()

                for x,y in [(-1,0),(1,0),(0,-1),(0,1)]:
                    dx,dy = i+x, j+y
                    if dx < 0 or dy < 0 or dx >= m or dy >=n:
                        continue
                    
                    if grid[dx][dy] == "1":
                        grid[dx][dy] = "0"
                        q.append((dx,dy))

        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    grid[i][j] = "0"
                    q.append((i,j))
                    bfs()
                    ans +=1

        return ans