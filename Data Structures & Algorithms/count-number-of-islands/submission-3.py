from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        q = deque()
        ans = 0

        def bfs():
            while q:
                r,c = q.popleft()

                for rn,cn in [(1,0),(-1,0),(0,-1),(0,1)]:
                    xr,xc = rn + r, cn+c

                    if xr < 0 or xc < 0 or xr >= m or xc >= n or grid[xr][xc] == "0":
                        continue

                    if  grid[xr][xc] == "1":
                        grid[xr][xc] = "0"
                        q.append((xr,xc))

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    grid[i][j] = "0"
                    ans += 1
                    q.append((i,j))
                    bfs()

        return ans