class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        maxx = 0
        for r in range(len(prices)):
            # print("b: ",l,r)
            while l < r and prices[l] >= prices[r]:
                # print("w: ",l,r)
                l+=1
            maxx = max(maxx, prices[r]-prices[l])

        return maxx