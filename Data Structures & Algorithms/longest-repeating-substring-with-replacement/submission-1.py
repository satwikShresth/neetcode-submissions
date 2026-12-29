from collections import Counter
class Solution:
    
    def characterReplacement(self, s: str, k: int) -> int:
        diff = Counter()
        l = 0
        maxx = 0

        def cal_diff(diff):
            curr_total =  sum(diff.values())
            maxx_s = diff.most_common(1)[0][1]
            # print(diff)
            # print(curr_total,maxx_s)
            # print(curr_total - maxx_s)
            return curr_total - maxx_s


        for r in range(len(s)):
            # print(s[r])
            # print(diff)
            diff[s[r]] += 1
            while l < r and  k < cal_diff(diff):
                # print(cal_diff(diff))
                diff[s[l]] -= 1
                l +=1
            
            maxx = max(maxx, sum(diff.values()))

        return maxx