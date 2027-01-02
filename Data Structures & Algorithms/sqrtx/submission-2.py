class Solution:
    def mySqrt(self, x: int) -> int:
        l,r = 0, x + 1 


        while l<r:
            mid = (l+r) // 2

            if mid*mid == x:
                return mid
            elif mid*mid > x:
                r = mid
            else:
                l = mid + 1

        return r - 1