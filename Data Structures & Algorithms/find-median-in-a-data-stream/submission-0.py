import heapq

class MedianFinder:

    def __init__(self):
        self.small = []   # max heap, stored as negatives
        self.large = []   # min heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)                         # step 1
        heapq.heappush(self.large, -heapq.heappop(self.small))   # step 2

        if len(self.large) > len(self.small):                    # step 3
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):    # odd count
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2