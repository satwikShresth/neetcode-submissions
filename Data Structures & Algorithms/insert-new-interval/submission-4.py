from collections import deque

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # find where newInterval belongs
        i = 0
        while i < len(intervals) and intervals[i][0] < newInterval[0]:
            i += 1

        q = deque(intervals[:i] + [newInterval] + intervals[i:])
        ans = []

        while q:
            l, r = q.popleft()
            if not q:
                ans.append([l, r])
                break

            l1, r1 = q.popleft()
            if r >= l1:
                q.appendleft([l, max(r, r1)])
            else:
                ans.append([l, r])
                q.appendleft([l1, r1])

        return ans