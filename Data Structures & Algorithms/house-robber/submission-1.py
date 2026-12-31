# 2, 9, 8, 3, 6
# 2, 9, 10, 3, 16
# 16, 9, 16, 3, 16
# 16, 9, 16, 12, 16
# 16, 12, 
class Solution:
    def rob(self, nums: List[int]) -> int:
        mem = [-1] * len(nums)

        def back(i):
            if i >= len(nums):
                return 0

            if mem[i] != -1:
                return mem[i]

            #rob
            robbed= back(i+2) + nums[i]

            #not rob
            forgiven = back(i+1)

            print(i,robbed,forgiven)

            mem[i] = max(robbed,forgiven)
            print(mem)

            return mem[i]

        return back(0)
