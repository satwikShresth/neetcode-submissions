from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m = len(grid)        
        n = len(grid[0])
        INF = 2147483647
        q = deque([])
        cost = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append((i, j))


        while q:
            i,j = q.popleft()
            for di,dj in [(-1,0),(1,0),(0,-1),(0,1)]:
                xi, xj = i + di, j + dj
                if xi < 0 or xj < 0 or xi >= m or xj >= n:
                    continue
                if grid[xi][xj] != INF:
                    continue

                grid[xi][xj] = grid[i][j] + 1
                q.append((xi, xj))