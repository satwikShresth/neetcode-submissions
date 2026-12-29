class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums.sort()
        maxR = len(nums) - 1

        for idx, val in enumerate(nums):
            if val > 0:
                break
            if idx > 0 and nums[idx-1] == val:
                continue

            l = idx + 1
            while maxR > l and val + nums[l] + nums[maxR] > 0:
                maxR -= 1

            r = maxR
            while l < r:
                total = val + nums[l] + nums[r]
                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else:
                    ans.append([val, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1

        return ans