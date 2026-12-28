from collections import deque
from math import inf

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = [[] for _ in range(n)]
        for u, v, t in times:
            graph[u-1].append((v-1, t))     # convert to 0 indexed once

        cost = [inf] * n
        cost[k-1] = 0
        q = deque([k-1])                    # no special first loop needed

        while q:
            node = q.popleft()
            for nei, c in graph[node]:
                new_cost = cost[node] + c
                if new_cost < cost[nei]:    # only push if it improved
                    cost[nei] = new_cost
                    q.append(nei)

        ans = max(cost)
        return ans if ans != inf else -1