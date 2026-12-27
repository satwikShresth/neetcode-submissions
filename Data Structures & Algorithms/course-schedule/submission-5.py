# 0: [1]
# 1: [0]
from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [ [] for i in range(numCourses)]
        indegree = [0] * numCourses

        for k,v in prerequisites:
            graph[k].append(v)
            indegree[v] += 1


        q = deque([idx for idx,val in enumerate(indegree) if val == 0])

        while q:
            node = q.popleft()
            for n in graph[node]:
                indegree[n] -= 1

                # if no indegree left
                if indegree[n] == 0:
                    q.append(n)


        return all(i == 0 for i in indegree)