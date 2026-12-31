from collections import Counter
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        rr = [-v for v in Counter(tasks).values()]
        heapq.heapify(rr)

        cycle = 0
        while rr:
            ran = min(n + 1, len(rr))
            hold = [heapq.heappop(rr) + 1 for _ in range(ran)]

            for freq in hold:
                if freq < 0:
                    heapq.heappush(rr, freq)

            cycle += n + 1 if rr else ran

        return cycle