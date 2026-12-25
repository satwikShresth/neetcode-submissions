class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        stack = []

        def dfs(i,j,path=""):
            if i > n or  j > n:
                return
            
            if i == j == n:
                res.append(path)
                return

            ##open
            dfs(i+1,j,path+"(")

            ##close
            if i > j:
                dfs(i,j+1,path+")")

        dfs(0,0)
        return res