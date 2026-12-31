import numpy as np

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        d = np.array([x * x + y * y for x, y in points])
        idx = np.argpartition(d, k - 1)[:k]
        return [points[i] for i in idx.tolist()]