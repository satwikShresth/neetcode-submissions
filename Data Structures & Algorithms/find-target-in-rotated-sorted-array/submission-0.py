class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0,len(nums) -1

        while left < right:
            mid = (left + right) //2

            if nums[mid] > nums[right]:
                left = mid+1
            else:
                right = mid

        def binary(l,r,t):
            while l <= r:
                m = (l+r )//2

                if nums[m] == t:
                    return m
                elif nums[m] > t:
                    r= m -1
                else:
                    l = m +1

            return -1
        
        answer = binary(left,len(nums)-1,target)
        if answer == -1:
            answer = binary(0,left-1,target)

        return answer