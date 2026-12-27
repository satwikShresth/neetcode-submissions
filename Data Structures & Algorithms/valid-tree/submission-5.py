from collections import deque


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # -1: unvisited
        # 0: on path
        # 1: visited
        graph = [[] for i in range(n)]
        visited = [-1] * n

        for k, v in edges:
            graph[k].append(v)
            graph[v].append(k)

        q = deque([0])
        vall = 0
        visited[0] = 0

        while q:
            node = q.popleft()
            vall +=1
            for nei in graph[node]:
                if visited[nei] == -1:
                    visited[nei] = node
                    q.append(nei)
                    continue

                if visited[node] != nei:
                    return False

        return vall == n
