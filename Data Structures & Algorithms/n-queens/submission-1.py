def transpose(matrix):
    return [list(row) for row in zip(*matrix)]

class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        self.search_first = math.ceil(n/2)
        ans = []
        uI =  set()
        uJ = set()
        diag = set()
        anti = set()
        path = []

        def add_to_path(i,j):
            uI.add(i)
            uJ.add(j)
            diag.add(i-j)
            anti.add(i+j)
            path.append([i,j])

        def remove_from_path(i,j):
            path.pop()
            uI.remove(i)
            uJ.remove(j)
            diag.remove(i-j)
            anti.remove(i+j)

        def checkValid(i, j):
                
            return  (i not in uI and j not in uJ and (i - j) not in diag and (i + j) not in anti)

        def back(i,j):
            if len(path) == n:
                ans.append(path.copy())
                return

            if i < 0 or i >= n or j < 0 or j >= n or (len(path)==0 and j >= self.search_first):
                return


            #place queen
            #everytime we place a queen we change row
            if checkValid(i,j):
                add_to_path(i,j)
                # print(path)
                back(i+1,0)
                remove_from_path(i,j)

            #dont place queen
            #everytime we skip a we change col

            back(i,j+1)

        back(0,0)

        # step 2: ADDED, build the boards after backtracking is done
        res = []
        for p in ans:
            board = []
            for i, j in p:
                board.append("." * j + "Q" + "." * (n - 1 - j))
            res.append(board)

            # mirror, skipping the middle column
            if board[0] != board[0][::-1]:
                res.append([row[::-1] for row in board])


        return res