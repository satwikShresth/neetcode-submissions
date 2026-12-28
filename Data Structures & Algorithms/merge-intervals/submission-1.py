from collections import deque
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        m = len(intervals)
        intervals.sort(key = lambda x:x[0])
        q = deque(intervals)
        answer = []
        
        while q:
            l,r = q.popleft()
            if not q:
                answer.append([l,r])
                break

            ld,rd = q.popleft()

            if r >= ld and l <= ld:
                q.appendleft([l,max(r,rd)])
            else:
                answer.append([l,r])
                q.appendleft([ld,rd])

        return answer