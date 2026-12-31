from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        rr = [-v for v in Counter(tasks).values()]
        heapq.heapify(rr)
        wait = deque()                      # (ready cycle, freq)

        cycle = 0
        while rr or wait:
            cycle += 1

            if not rr:                      # nothing available: skip the idle time
                cycle = wait[0][0]

            if wait and wait[0][0] <= cycle:   # cooldown is over
                heapq.heappush(rr, wait.popleft()[1])

            freq = heapq.heappop(rr) + 1    # greedy: most copies left
            if freq < 0:
                wait.append((cycle + n + 1, freq))

        return cycle