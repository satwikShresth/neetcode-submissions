# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root:
            return TreeNode(val=val)
        q = deque([root])

        while q:
            node = q.popleft()
            # print(node.val)

            if node.val < val:
                if node.right:
                    q.append(node.right)
                else:
                    node.right = TreeNode(val=val)
                    break
            else:
                if node.left:
                    q.append(node.left)
                else:
                    node.left = TreeNode(val=val)
                    break

        return root