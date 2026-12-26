from collections import deque
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])
        q = deque()
        

        for i in [0, m-1]:            # was [0,-1]
            for j in range(n):
                if board[i][j] == 'O':
                    board[i][j] = 'P'
                    q.append((i,j))

        for i in range(1,m-1):
            for j in [0, n-1]:        # was [0,-1]
                if board[i][j] == 'O':
                    board[i][j] = 'P'
                    q.append((i,j))

        while q:
            i,j = q.popleft()

            for di,dj in [(-1,0),(1,0),(0,-1),(0,1)]:
                xi, xj = i + di, j + dj

                if xi < 0 or xj < 0 or xi >= m or xj >= n or board[xi][xj] == "X" or board[xi][xj] == "P":
                    continue
                
                if board[xi][xj] == 'O':
                    board[xi][xj] = 'P'
                    q.append((xi,xj))

        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O': 
                    board[i][j] = 'X'
                elif board[i][j] == 'P': 
                    board[i][j] = 'O'


