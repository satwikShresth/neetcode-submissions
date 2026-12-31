from collections import Counter
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        c = Counter(tasks)
        rr = [(-v, 0, k) for k, v in c.items()]
        heapq.heapify(rr)

        cycle = 1
        while rr:
            hold = []
            ran = False                           # new

            while rr:
                freq, cy, key = heapq.heappop(rr)

                if cy > 0 and cycle - cy < n + 1:
                    hold.append((freq, cy, key))
                else:
                    ran = True                    # new
                    freq += 1
                    if freq < 0:
                        hold.append((freq, cycle, key))
                    break

            if ran:
                cycle += 1
            else:
                # everything is cooling: skip to when the first one is ready
                cycle = min(cy for _, cy, _ in hold) + n + 1

            for t in hold:
                heapq.heappush(rr, t)

        return cycle - 1