class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums.sort()

        # [-4, -1, -1, 0, 1, 2, 4]
        # [1, 1, 0, -1, -2]
        maxR = len(nums) - 1
        for idx, val in enumerate(nums):
            if val > 0:
                break
            
            if idx > 0 and nums[idx-1] == val:
                continue
            
            l = idx+1
            r = len(nums)-1

            while l < r:
                sum2 = -1 * (nums[l]+nums[r])

                if sum2 > val:
                    l+=1
                elif sum2 < val:
                    r-=1
                else:
                    ans.append([val,nums[l],nums[r]])
                    l+=1
                    r-=1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1





        return ans 
        