class Solution:
    def trap(self, height: List[int]) -> int:
        water = [0] * len(height)

        lMax = 0
        for l, i in enumerate(height):
            water[l] = max(lMax - i,0)
            lMax = max(lMax, i)

        height.reverse()
        rMax = 0
        for l, i in enumerate(height):
            r = len(height) - 1 - l
            water[r] = min(water[r],max(rMax - i,0))
            rMax = max(rMax, i)

        return sum(water)