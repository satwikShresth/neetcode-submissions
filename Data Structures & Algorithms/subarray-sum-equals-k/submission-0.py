from collections import defaultdict
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_counts = defaultdict(int)
        prefix_counts[0] = 1
        running_sum = 0
        ans = 0

        for i in range(len(nums)):
            running_sum += nums[i]
            val_to_find =  running_sum - k
            # print(running_sum, val_to_find,[(k,v)for k,v in prefix_counts.items()])

            if val_to_find in prefix_counts:
                ans+=prefix_counts[val_to_find]

            prefix_counts[running_sum] += 1

        return ans