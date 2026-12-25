from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m = len(heights)
        n = len(heights[0])
        pacific = deque()
        graph = [[0]*n for _ in range(m)]

        for i in range(m):
            pacific.append((i,0))
            graph[i][0] = 1                  # mark when appending

        for j in range(1,n):
            pacific.append((0,j))
            graph[0][j] = 1                  # mark when appending

        while pacific:
            i,j = pacific.popleft()

            for di,dj in [(-1,0),(1,0),(0,-1),(0,1)]:
                xi,xj = i+di,j+dj

                if xi < 0 or xj < 0 or xi >= m or xj >= n:
                    continue

                currHeight = heights[i][j]
                height = heights[xi][xj]

                if height >= currHeight and graph[xi][xj] != 1:   # was <=
                    graph[xi][xj] = 1        # mark when appending
                    pacific.append((xi,xj))

        result = set()
        atlantic = deque()

        for i in range(m):
            atlantic.append((i,n-1))
            graph[i][n-1] += 2               # mark when appending

        for j in range(n-1):                 # was range(n), corner was added twice
            atlantic.append((m-1,j))
            graph[m-1][j] += 2               # mark when appending

        while atlantic:
            i,j = atlantic.popleft()

            if graph[i][j] == 3:             # moved out of the neighbor loop
                result.add((i,j))

            for di,dj in [(-1,0),(1,0),(0,-1),(0,1)]:
                xi,xj = i+di,j+dj

                if xi < 0 or xj < 0 or xi >= m or xj >= n:
                    continue

                currHeight = heights[i][j]
                height = heights[xi][xj]

                if height >= currHeight and graph[xi][xj] < 2:    # was <= and > 1
                    graph[xi][xj] += 2       # mark when appending
                    atlantic.append((xi,xj))

        return list(result)