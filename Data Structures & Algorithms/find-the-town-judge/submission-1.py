from collections import deque
class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        graph = [0]*n
        trust_vote = [0]*n

        for (i,j) in trust:
            trust_vote[j-1]+=1
            graph[i-1] += 1


        # for i in range(n):
        #     q = deque([i])

        #     while q:
        #         node = q.popleft()
                
        #         for nei in graph[node]:
        #             if 

        print(graph)
        print(trust_vote)
        for idx,i in enumerate(trust_vote):
            if i == n-1 and graph[idx] == 0:
                return idx+1
        return -1