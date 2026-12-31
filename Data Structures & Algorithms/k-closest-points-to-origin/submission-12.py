from heapq import heapify, heapreplace

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = [(-(x * x + y * y), x, y) for x, y in points[:k]]
        heapify(heap)
        far = -heap[0][0]

        for x, y in points[k:]:
            d = x * x + y * y
            if d < far:
                heapreplace(heap, (-d, x, y))
                far = -heap[0][0]

        return [[x, y] for _, x, y in heap]