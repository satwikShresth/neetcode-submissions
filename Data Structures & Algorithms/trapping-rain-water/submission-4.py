class Solution:
    def trap(self, height: List[int]) -> int:
        water = [0] * len(height)

        # lMax = 0
        # for l, i in enumerate(height):
        #     water[l] = max(lMax - i,0)
        #     lMax = max(lMax, i)

        # height.reverse()
        # rMax = 0
        # for l, i in enumerate(height):
        #     r = len(height) - 1 - l
        #     water[r] = min(water[r],max(rMax - i,0))
        #     rMax = max(rMax, i)

        lMax = 0
        rMax = 0
        for l in range(len(height)):
            r = len(height) - 1 - l
            li = height[l]
            ri = height[r]

            currlW = max(lMax - li,0) 
            water[l] = min(water[l],currlW) if l > r else currlW 
            lMax = max(lMax, li)

            currrW =  max(rMax - ri,0)
            water[r] = min(water[r],currrW) if l >= r else currrW
            rMax = max(rMax, ri)


        return sum(water)