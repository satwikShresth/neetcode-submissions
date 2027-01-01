import heapq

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

# FIX: wrap around, so 0 to 9 is 1 turn and not 9
def dist(a, b):
    d = abs(int(a) - int(b))
    return min(d, 10 - d)

class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        startingVal = "0000"
        visited = set(deadends)
        # FIX: removed visited.add(startingVal), it hid "0000" being a deadend
        cost = 0
        for idx in range(len(startingVal)):
            cost += dist(target[idx], startingVal[idx])

        # FIX: first item is the priority (depth + cost), depth is 0 here
        q = [(cost,cost,startingVal,0)]

        while q:
            _,cost,val,depth = heapq.heappop(q)

            # FIX: mark visited when popped, not when pushed
            if val in visited:
                continue
            visited.add(val)

            if val == target:
                return depth

            for i in range(len(target)):
                curr_val = val[i]
                base = cost - dist(target[i], curr_val)
                negative_turn,positive_turn = turns[curr_val]

                neg = val[:i] + negative_turn + val[i+1:]
                if neg not in visited:
                    neg_cost = base + dist(target[i], negative_turn)
                    # FIX: heappush instead of append, and depth is in the priority
                    heapq.heappush(q, (depth+1+neg_cost,neg_cost,neg,depth+1))

                pos = val[:i] + positive_turn + val[i+1:]
                if pos not in visited:
                    pos_cost = base + dist(target[i], positive_turn)
                    # FIX: same as above
                    heapq.heappush(q, (depth+1+pos_cost,pos_cost,pos,depth+1))

        return -1