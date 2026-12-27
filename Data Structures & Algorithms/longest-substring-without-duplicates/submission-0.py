class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        p2 = 0
        maxx = 0
        match = set()

        for p1 in range(len(s)):
            while p2 < len(s):
                match.add(s[p2])
                if len(match) != p2 - p1 + 1:   # duplicate, set didn't grow
                    break
                p2 += 1
                maxx = max(maxx, p2 - p1)       # p2 already moved, so no +1

            match.remove(s[p1])

        return maxx