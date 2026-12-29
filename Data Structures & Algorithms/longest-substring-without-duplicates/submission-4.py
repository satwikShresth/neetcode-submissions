class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        p1 = 0
        maxx = 0 

        for p2 in range(len(s)):
            while p1 < len(s) and s[p1] not in seen:
                # print(len(seen),p1,p2,p1-p2+1)
                seen.add(s[p1])
                p1+=1

            maxx = max(p1-p2,maxx)
            seen.remove(s[p2])

        return maxx