# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
from collections import deque
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def dfs(rt):
            if not rt:
                return None
            

            l = dfs(rt.left)
            r = dfs(rt.right)

            if rt.val == p.val or rt.val == q.val:
                return rt
            
            if l and r:
                return rt

            if l:
                return l
            
            if r:
                return r

            return None

        return dfs(root)