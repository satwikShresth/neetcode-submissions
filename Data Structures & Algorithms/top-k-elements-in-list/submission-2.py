from collections import defaultdict
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mapp = defaultdict(int)
        for i in nums:
            mapp[i] += 1


        res = []
        for key,val in mapp.items():
            heapq.heappush(res,(val,key))
            if len(res) > k:
                heapq.heappop(res)
            



        return [ key  for _,key in res]