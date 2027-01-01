import heapq
from collections import deque

turns={
    "0":["9","1"],
    "1":["0","2"],
    "2":["1","3"],
    "3":["2","4"],
    "4":["3","5"],
    "5":["4","6"],
    "6":["5","7"],
    "7":["6","8"],
    "8":["7","9"],
    "9":["8","0"],
}

class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        startingVal = "0000"
        visited = set(deadends)
        if startingVal in visited:
            return -1
            
        visited.add(startingVal)
        cost = 0
        for idx in range(len(startingVal)):
            cost += abs(int(target[idx]) - int(startingVal[idx]))

        q = deque([(cost,startingVal,0)])

        while q:
            cost,val,depth = q.popleft()
            if val == target:
                return depth

            for i in range(len(target)):
                # for j in [1,-1]:
                curr_val = val[i]
                cost -= abs(int(target[i]) - int(curr_val))
                negative_turn,positive_turn = turns[curr_val]

                neg = val[:i] +  negative_turn + val[i+1:]
                if neg not in visited:
                    visited.add(neg)
                    q.append((cost + abs(int(target[i]) - int(negative_turn)),neg,depth+1))

                pos = val[:i] +  positive_turn + val[i+1:]
                if pos not in visited:
                    visited.add(pos)
                    q.append((cost+ abs(int(target[i]) - int(positive_turn)),pos,depth+1))

        return -1

#bfs
#graph
# 0->1->....->9->0
#graph is 10x10
#0 0 0 0
#1 1 1 1 
#2 2 2 2 
#3 3 3 3 
#4 4 4 4 
# for range(4)
# +1 -1