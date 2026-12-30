# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# from collections import deque
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        # q1 = deque()
        # q2 = deque()

        summ1 = l1.val
        summ2 = l2.val


        l1 = l1.next
        l2 = l2.next

        power = 1
        while l1 or l2:
            if l1:
                summ1 = (l1.val * (10 ** power)) + summ1
                l1 = l1.next 

            if l2:
                summ2 = (l2.val * (10 ** power)) + summ2
                l2 = l2.next

            power+=1
            # print(summ1,summ2)

        # print(summ1,summ2)
        summ = summ1 + summ2
        # print(summ)

        head = tail = ListNode()
        while summ != 0:
            tail.next = ListNode(summ % 10)
            # print(summ%10)
            summ = summ // 10
            tail = tail.next

        return head.next if head.next else head