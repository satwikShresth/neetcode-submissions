from collections import defaultdict,deque
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        preReq = [set() for _ in range(numCourses)]

        for a,b in prerequisites:
            graph[a].append(b)
            indegree[b]+=1

        q = deque([ a for a in range(numCourses) if indegree[a] == 0 ])

        # print(indegree)
        # print(q)
        while q:
            idx = q.popleft()
            # print(idx)
            for nei in graph[idx]:
                # print(nei)
                indegree[nei] -= 1
                preReq[nei].add(idx)
                preReq[nei] |= preReq[idx]
                if indegree[nei] == 0:
                    q.append(nei)

        # print(preReq)
        return[ a in preReq[b] for a,b in queries]