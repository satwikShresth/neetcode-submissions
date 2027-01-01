class Solution:
    #d1
    # 1 0 2
    # 1 2 0

    # 0 1 2
    #d2
    # 1 2 0
    # 0 2 1

    # 2 1 0
    # 2 0 1

    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        ans = set()
        def swap(idx,sidx):
            nums[idx],nums[sidx] =  nums[sidx],nums[idx]  

        def back(i):
            tpl = tuple(num for num in nums)

            if tpl not in ans:
                ans.add(tpl)
            else:
                return
            
            for j in range(len(nums)):
                swap(i,j)
                back(i)
                swap(j,i)

            back(i+1)
        
        back(0)
        return [ i for i in ans]
