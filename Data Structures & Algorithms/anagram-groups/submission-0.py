from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mapp = defaultdict(list)

        for s in strs:
            mapp["".join(sorted(s))].append(s)

        return list(mapp.values())