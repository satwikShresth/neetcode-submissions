class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #add padding
        product1 = []

        rp = 1
        for i in nums:
            rp = i*rp
            product1.append(rp)

        product2 = []
        rp = 1
        for i in reversed(nums):
            rp = i*rp
            product2.append(rp)

        product2.reverse()

        product1 = [1] + product1 + [1]
        product2 = [1] + product2 + [1]
        answer = []
        # print(product1)
        # print(product2)
        for i in range(1,len(product1)-1):
            answer.append(
                product1[i-1]
                * product2[i+1]
            )
        return answer
        # 0 1        1*2     1*2*3 1*2*3*4 0
        # 0 1*2*3*4  2*3*4   3*4   4       0
