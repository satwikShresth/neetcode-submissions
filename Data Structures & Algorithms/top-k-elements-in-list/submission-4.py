from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mapp = defaultdict(int)
        maxx = 0
        for i in nums:
            mapp[i] += 1
            maxx = max(maxx,mapp[i])

        buckets = [[] for _ in range(maxx)]

        for key,val in mapp.items():
            buckets[val-1].append(key)

        buckets.reverse()
        print(buckets)

        ret = []
        for i in buckets:
            if i != 0:
                ret += i

            if len(ret) >= k :
                break
        return ret
