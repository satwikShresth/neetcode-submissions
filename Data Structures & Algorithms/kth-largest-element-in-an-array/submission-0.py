import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify_max(nums)

        return [heapq.heappop_max(nums) for _ in range(k)].pop(-1)

        # for i in nums:
        #     if k >= len(num):