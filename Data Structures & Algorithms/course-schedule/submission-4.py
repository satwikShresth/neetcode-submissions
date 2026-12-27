#.    0.
#. 1.    2.
#.    3.
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        for k,v in prerequisites:
            graph[k].append(v)

        state = [-1] * numCourses
        # -1 unvisited
        # 0 path
        # 1 visited
        def dfs(root):
            if state[root] == 0:
                return False
            if state[root] == 1:
                return True

            state[root] = 0
            for n in graph[root]:
                if not dfs(n):
                    return False
            state[root] = 1
            return True
        
        return all( dfs(i) for i in range(numCourses))
            