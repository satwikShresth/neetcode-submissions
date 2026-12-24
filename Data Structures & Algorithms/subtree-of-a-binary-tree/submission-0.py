# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def dfs(root, sub):
            if not root and not sub:
                return True

            if not root or not sub or root.val != sub.val:
                return False

            l = dfs(root.left, sub.left)
            r = dfs(root.right, sub.right)

            return l and r

        if not subRoot:
            return True

        if not root:
            return False

        return dfs(root,subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
