from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque([])
        m = len(grid)
        n = len(grid[0])
        wave = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i,j,0))

        while q:
            i,j,w = q.popleft()
            wave = max(wave,w)
            for di,dj in [(-1,0),(1,0),(0,-1),(0,1)]:
                xi,xj = i+di, j +dj

                if xi < 0 or xj < 0 or xi >= m or xj >= n:
                    continue

                cell = grid[xi][xj]

                if cell == 0 or cell == 2:
                    continue

                grid[xi][xj] = 2
                q.append((xi,xj,w+1))
        
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    return -1

        return wave