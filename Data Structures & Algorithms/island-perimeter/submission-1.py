from collections import deque
class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        # 4 if neighbour 
        # 4 2 2 2
        # 0 2 0 0
        [0,4,2,2,2,2]
        [0,0,2,0,0,0]
        [0,2,2,0,0,2]

        [0, 4, 2, 2, 2, 2]
        [0, 0, 0, 0, 0, 2]
        [0, 2, 4, 0, 0, 2]
        [0, 0, 0, 0, 0, 0]

        [0, 4, 2, 0, 2, 0]
        [0, 0, 2, 2, 0, 4]
        [0, 2, 2, 0, 0, 2]
        [0, 0, 0, 0, 0, 0]
 
        
        #
        #
        #

        # 0 0 2 2
        m = len(grid)
        n = len(grid[0])
        per_unit = 4

        q = deque()
        visited = set()
        def find_first():
            for i in range(m):
                for j in range(n):
                    if grid[i][j] == 1:
                        q.append((i,j))
                        visited.add((i,j))               
                        return

        find_first()
        answer = 0
        while q:
            i,j = q.popleft()
            answer+=4

            for x,y in [ (0,-1), (0,1),(1,0), (-1,0) ]:
                di,dj = i+x, j+y
                
                if di < 0 or dj < 0 or di >= m or dj >= n or grid[di][dj] == 0:
                    continue

                answer -= 1

                if (di,dj) not in visited:
                    visited.add((di,dj))
                    q.append((di,dj))

        print(grid)

        return answer