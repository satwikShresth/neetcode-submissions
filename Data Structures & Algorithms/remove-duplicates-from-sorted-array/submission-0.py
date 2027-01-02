class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        p1 = p2 = 0
        while p2 < len(nums)-1:
            
            while p2 < len(nums)-1 and nums[p1] == nums[p2]:
                p2+=1

            if nums[p1] != nums[p2]:
                p1+=1
                nums[p1] = nums[p2]

        return p1+1