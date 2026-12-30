from collections import defaultdict, Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        cc = Counter(t)
        ans = []

        r = 0
        for l in range(r,len(s)):

            while r < len(s) and any( i > 0  for i in cc.values()):
                if s[r] in cc:
                    cc[s[r]] -= 1
                r+= 1
            
            if (all(i<= 0 for i in cc.values()) ) and (not ans or r - l < ans[1] - ans[0]):
                ans = [l,r]

            if s[l] in cc: 
                cc[s[l]] += 1

        return s[ans[0]:ans[1]] if ans else ""