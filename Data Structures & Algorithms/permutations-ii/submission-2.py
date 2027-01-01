class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        ans = []
        def swap(idx,sidx):
            nums[idx],nums[sidx] =  nums[sidx],nums[idx]  

        def back(i):
            if i == len(nums):          # only save when complete
                ans.append(nums[:])
                return

            seen = set()                # your "not in ans" check, moved here
            for j in range(i, len(nums)):   # start at i, not 0
                if nums[j] in seen:
                    continue
                seen.add(nums[j])
                swap(i,j)
                back(i+1)               # was back(i)
                swap(j,i)
        
        back(0)
        return ans