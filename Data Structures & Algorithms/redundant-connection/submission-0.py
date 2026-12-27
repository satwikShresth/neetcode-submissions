from collections import deque, defaultdict

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        degree = {node: len(graph[node]) for node in graph}
        q = deque(node for node in graph if degree[node] == 1)

        while q:
            node = q.popleft()
            for nei in graph[node]:
                degree[nei] -= 1
                if degree[nei] == 1:
                    q.append(nei)

        for a, b in reversed(edges):
            if degree[a] >= 2 and degree[b] >= 2:
                return [a, b]