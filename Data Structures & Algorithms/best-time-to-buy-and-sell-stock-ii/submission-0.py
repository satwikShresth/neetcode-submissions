class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        nextdayDiff= [ j for j in [prices[i] - prices[i-1] for i in range(1, len(prices))] if j > 0]
        print(nextdayDiff)
        return sum(nextdayDiff)
