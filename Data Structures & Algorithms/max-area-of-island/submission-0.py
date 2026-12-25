class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxx = 0
        m = len(grid)
        n = len(grid[0])

        def dfs(i,j):
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] == 0:
                return 0

            grid[i][j] = 0

            l = dfs(i-1,j) 
            r = dfs(i+1,j)
            u = dfs(i,j-1) 
            d = dfs(i,j+1)

            return 1 + l + r + u + d

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    maxx = max(dfs(i,j),maxx)

        return maxx