class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        n = [0] * len(nums)

        for i in nums:
            if n[i-1]>0:
                return i
            n[i-1]+=1