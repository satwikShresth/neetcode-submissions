from collections import deque

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        graph = [[] for _ in range(n + 1)]
        degree = [0] * (n + 1)

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
            degree[a] += 1
            degree[b] += 1

        q = deque(i for i in range(1, n + 1) if degree[i] == 1)

        while q:
            node = q.popleft()
            for nei in graph[node]:
                degree[nei] -= 1
                if degree[nei] == 1:
                    q.append(nei)

        for a, b in reversed(edges):
            if degree[a] >= 2 and degree[b] >= 2:
                return [a, b]