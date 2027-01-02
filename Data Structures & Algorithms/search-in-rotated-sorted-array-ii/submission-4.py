class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        end = len(nums) - 1
        while end > 0 and nums[end] == nums[0]:
            end -= 1

        l, r = 0, end
        while l < r:
            mid = (l + r) // 2

            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        
        # minimum_number = r+1
        def binary_search(l,r):
            while l<r:
                mid = (l+r) // 2
                # print(mid,nums[mid])
                if target == nums[mid]:
                    return True
                elif nums[mid] > target:
                    r = mid
                else:
                    l = mid + 1

            return nums[r] == target

        l1,r1 = 0,r-1
        l2,r2 = r,end
        print(l1,r1)
        print(l2,r2)

        return binary_search(l1,r1) or binary_search(l2,r2)