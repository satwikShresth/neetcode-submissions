class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo = 0
        hi = len(nums) - 1
        while lo <= hi:
            mid = (hi + lo) // 2

            if nums[mid] == target:
                return mid

            if nums[lo] <= nums[mid]:
                # target in sorted left
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                #targert in sorted right
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid -1 
        return -1 

            


        