import random

def find_k(nums,k_val):
    k = 0
    for x in nums:
        if x != k_val:
            nums[k] = x
            k += 1
    return k



class Solution:
    def majorityElement(self, nums):
        n = len(nums)
        left = len(nums)
        while True:
            candidate = random.choice(nums[:left])
            left = find_k(nums,candidate)

            if n - left > n//2:
                return candidate 