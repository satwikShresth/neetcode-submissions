class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lo = prices[0]
        maxi = 0
        for price in prices:
            if price < lo:
                lo = price
            if (price - lo) > maxi:
                maxi = price - lo
        return maxi
        