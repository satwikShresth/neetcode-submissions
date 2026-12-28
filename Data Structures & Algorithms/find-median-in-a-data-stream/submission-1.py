import heapq
class MedianFinder:

    def __init__(self):
        self.small = []
        self.large = []
        

    def addNum(self, num: int) -> None:
        # pushing to smaller
        # finding the largest 
        heapq.heappush(self.small,-1 * num)

        # add it to the larger array pile and then balance
        heapq.heappush(self.large,-1 * heapq.heappop(self.small))

        if len(self.large) > len(self.small):
             heapq.heappush(self.small,-1 * heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -1 * self.small[0]

        return ((-1 * self.small[0]) + self.large[0] )/2
        