class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        maxx = 0

        for p2 in range(n):
            if p2 > 0 and s[p2] == s[p2-1]:
                continue                    # skip repeats

            diff = 0                        # new target, start over
            p1 = p2
            while p1 < n:
                if s[p1] != s[p2]:
                    if diff == k:
                        break
                    diff += 1
                p1 += 1

            # leftover replacements can extend to the left
            maxx = max(maxx, min(n, p1 - p2 + k - diff))

        return maxx