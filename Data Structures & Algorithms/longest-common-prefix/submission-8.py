class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        curr = ""
        if len(strs) == 0:
            return curr
        if len(strs) == 1:
            return strs[0]

        strs.sort()

        curr = strs.pop()
        for idx in range(len(strs)):
            s = strs[idx]
            if len(curr) == 0:
                break

            if len(curr) > len(s):
                curr,s = s,curr

            while len(curr) != 0 and s[:len(curr)] != curr:
                curr = curr[:-1]

        return curr