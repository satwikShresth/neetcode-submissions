class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        curr = ""
        if len(strs)==0:
            return curr

        curr = strs.pop()
        for idx in range(len(strs)):

            s = strs[idx]
            if len(curr) > len(s):
                curr,s = s,curr

            if len(curr) == 0:
                break

            while len(curr) != 0 and s[:len(curr)] != curr:
                curr = curr[:-1]

        return curr