from collections import deque
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [ [] for i in range(n)]
        for k,v in edges:
            graph[k].append(v)
            graph[v].append(k)

        ret = 0

        visited = [-1] * n
        q = deque()
        def dfs(root):
            q.append(root)

            while q:
                node = q.pop()
                visited[node] = 0

                for i in graph[node]:
                    if visited[i] == -1:
                        q.append(i)


        for i in range(n):
            if visited[i] == -1:
                ret+=1 
                dfs(i)
                print(visited)


        return ret