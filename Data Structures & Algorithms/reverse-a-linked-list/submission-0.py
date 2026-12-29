# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        def dfs(node):
            if not node:
                return None, None

            new_head, new_tail = dfs(node.next)
            
            if new_head:
                new_tail.next = node
                node.next = None
                return new_head, node

            return node, node

        
        return dfs(head)[0]