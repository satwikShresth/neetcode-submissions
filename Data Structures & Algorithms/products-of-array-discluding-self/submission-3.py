class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #add padding
        product1 = [1]
        product2 = [1]


        for i in range(len(nums)):
            product1.append(
                product1[i]*nums[i]
            )

            p = - i - 1
            product2.append(
                product2[i]*nums[p]
            )

        product2.reverse()

        product1 = product1 + [1]
        product2 = [1] + product2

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
