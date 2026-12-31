import heapq

# (a+b)^2 - 2ab =  a^2 + b^2

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        ans = []

        for idx, p in enumerate(points):
            x, y = p
            opr = heapq.heappush
            if len(ans) >= k:
                opr = heapq.heappushpop

            opr(ans,[-((x ** 2) + (y ** 2)), [x,y]])



        return [p for _,p in ans]
