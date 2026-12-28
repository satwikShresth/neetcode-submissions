class Solution:
    def findMin(self, nums: List[int]) -> int:
        if nums[-1] > nums[0]:
            return nums[0]

        low, high = 0, len(nums) - 1
        lowest = nums[0]

        while low < high:
            mid = low + ((high - low) // 2)

            if nums[mid] > nums[high]:
                low = mid + 1
                lowest = min(nums[low],nums[mid], lowest)
            elif nums[mid] < nums[high]:
                high = mid - 1
                lowest = min(nums[mid], lowest)

        return lowest
