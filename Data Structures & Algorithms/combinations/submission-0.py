class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        comb = []
        ans = []
        def back(i=1):
            if len(comb) == k:
                # print(comb,len(comb) == k)
                ans.append(comb.copy())
                # print(ans)
                return

            if i > n:
                return

            comb.append(i)
            back(i+1)
            comb.pop()

            back(i+1)

        back()
        return ans