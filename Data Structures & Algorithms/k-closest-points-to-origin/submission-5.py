import heapq

# (a+b)^2 - 2ab =  a^2 + b^2

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        points.sort(key = lambda p:((p[0]+p[1])**2)-(2*p[0]*p[1]))
        return points[:k]
        ans = []

        for idx, p in enumerate(points):
            x, y = p
            ans.append((((x+y) ** 2) - (2*x*y), idx))

        heapq.heapify(ans)
        return [points[heapq.heappop(ans)[1]] for _ in range(k)]
