from collections import deque

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if not intervals:                      # added: empty input
            return [newInterval]

        q = deque(intervals)
        ll, rr = newInterval
        flag = True
        ans = []

        while q:
            l, r = q.popleft()

            if flag and ll <= l:               # added: new interval goes before this one
                q.appendleft([l, r])
                l, r = ll, rr
                flag = False

            if not q:
                if flag:                       # added: new interval goes at the end
                    q.append([ll, rr])
                    flag = False
                else:
                    ans.append([l, r])
                    continue

            l1, r1 = q.popleft()

            if flag:
                if l < ll < l1:
                    flag = False
                    q.appendleft([l1, r1])
                    q.appendleft([ll, rr])
                    q.appendleft([l, r])
                else:
                    ans.append([l, r])
                    q.appendleft([l1, r1])
                continue

            if l <= l1 and r >= l1:
                new = [l, max(r, r1)]          # changed: was r1
                q.appendleft(new)
            else:
                ans.append([l, r])
                q.appendleft([l1, r1])

        return ans