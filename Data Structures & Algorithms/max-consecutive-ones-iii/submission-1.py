#def sliding window
class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:

        l = 0
        zeros = 0
        maxx = 0

        for r,rval in enumerate(nums):
  
            zeros += 1 if rval == 0 else 0 

            while zeros > k:
                zeros -= 1 if nums[l] == 0 else 0
                l+=1


            maxx = max(maxx,r-l+1)

            

        return maxx