class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        p1 = 0
        maxx = 0
        for p2 in range(len(prices)):
            while p2 <= p1 and p1 < len(prices):
                # print(p1,p2)
                if prices[p1] >= prices[p2]:
                    maxx = max(prices[p1]-prices[p2],maxx)
                    p1+=1
                else:
                    break

        return maxx
                