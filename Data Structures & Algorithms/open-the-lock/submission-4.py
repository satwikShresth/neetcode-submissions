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
import heapq
class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        startingVal = "0000"
        visited = set(deadends)
        q = [(0,startingVal)]          # (depth, val)

        while q:
            depth,val = heapq.heappop(q)

            # mark visited when popped
            # this also handles "0000" being a deadend
            if val in visited:
                continue
            visited.add(val)

            if val == target:
                return depth

            for i in range(len(target)):
                negative_turn,positive_turn = turns[val[i]]

                neg = val[:i] + negative_turn + val[i+1:]
                if neg not in visited:
                    heapq.heappush(q, (depth+1,neg))

                pos = val[:i] + positive_turn + val[i+1:]
                if pos not in visited:
                    heapq.heappush(q, (depth+1,pos))

        return -1