from collections import deque


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        bitmap = [-1] * n
        graph = [[]for _ in range(n)]
        for k, v in edges:
            graph[k].append(v)
            graph[v].append(k)

        q = deque([0])
        bitmap[0] = 0

        while q:
            node = q.popleft()

            for n in graph[node]:
                # print(node,graph[node],n,bitmap)

                if bitmap[n] == -1:
                    bitmap[n] = node
                    q.append(n)
                    continue 

                if bitmap[node] != n:
                    return False


        return all(x != -1 for x in bitmap)