class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        curr = ""
        if len(strs) == 0:
            return curr
        if len(strs) == 1:
            return strs.pop()


        #lets just compare first two to get upper bound
        s1 = strs.pop()
        s2 = strs.pop()

        if len(s2) < len(s1):
            s1,s2 = s2,s1

        for idx, val in enumerate(s1):
            if val != s2[idx]:
                break

            curr += val


        for s in strs:
            if curr == 0:
                break

            if len(curr) > len(s):
                curr,s = s,curr

            while len(curr) != 0 and s[len(curr)-1] != curr[-1]:
                curr  = curr[:-1]


        return curr