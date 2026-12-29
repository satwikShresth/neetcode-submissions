class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxVol = -1

        l = 0
        r = len(heights)-1
        
        maxx = 0
        while l < r:
            dist = r-l
            maxVol = max(maxVol,dist * min(heights[l],heights[r]))

            if heights[l] < heights[r]:
                l+=1
            else:
                r-=1

        return maxVol