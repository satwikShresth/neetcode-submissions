import heapq
from math import inf

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = [[] for _ in range(n)]
        for u, v, t in times:
            graph[u-1].append((v-1, t))

        cost = [inf] * n
        cost[k-1] = 0
        heap = [(0, k-1)]                   # (cost, node)
        done = 0                            # nodes with a final cost

        while heap:
            curr_cost, node = heapq.heappop(heap)
            if curr_cost > cost[node]:      # outdated entry
                continue

            done += 1
            if done == n:                   # last node reached
                return curr_cost

            for nei, c in graph[node]:
                new_cost = curr_cost + c
                if new_cost < cost[nei]:
                    cost[nei] = new_cost
                    heapq.heappush(heap, (new_cost, nei))

        return -1                           # some node is unreachable