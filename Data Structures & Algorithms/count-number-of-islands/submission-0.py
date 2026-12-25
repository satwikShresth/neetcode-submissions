class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n= len(grid[0])
        self.grid = grid.copy()
        ret = 0

        def dfs(i,j):
            if i < 0 or i >= m or j < 0 or j >= n or self.grid[i][j] == "0":
                return
            
            self.grid[i][j] = "0"

            l = dfs(i,j-1)
            r = dfs(i,j+1)
            u = dfs(i-1, j)
            d = dfs(i+1,j)
            
            return

        count = 0 
        for i in range(m):
            for j in range(n):
                if self.grid[i][j]== "1":
                    count+=1
                    dfs(i,j)

        return count