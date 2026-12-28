import heapq
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        ticks = [ ]
        for i in range(len(position)):
            tick = (target-position[i])/speed[i]
            heapq.heappush(ticks,(-position[i],tick))

        carfleet = 1
        leader = heapq.heappop(ticks)
        # leaderPos = -1 * leader[0] 
        leaderTick = leader[1] 
        while ticks:
            curr = heapq.heappop(ticks)
            # currPos = -1 * curr[0]
            currTick = curr[1]

            if currTick > leaderTick:
                carfleet += 1
                leader = curr
                leaderTick = currTick

        return carfleet