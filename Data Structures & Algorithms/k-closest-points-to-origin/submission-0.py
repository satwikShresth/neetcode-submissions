import heapq


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        ans = []

        for idx, p in enumerate(points):
            x, y = p
            heapq.heappush(ans, ((x) ** 2 + (y) ** 2, idx))

        return [points[heapq.heappop(ans)[1]] for _ in range(k)]
