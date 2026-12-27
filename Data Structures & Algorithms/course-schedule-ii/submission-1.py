from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for i in range(numCourses)]
        indegree = [0] * numCourses
        order = []
        for k,v in prerequisites:
            graph[v].append(k)
            indegree[k]+=1

        q = deque([ idx for idx,val in enumerate(indegree) if val == 0])
        done = 0

        while q:
            node = q.popleft()
            order.append(node)
            done += 1
            for i in graph[node]:
                indegree[i] -= 1
                
                if indegree[i] == 0:
                    q.append(i)
        


        return order if len(order) == numCourses else []