# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        self.maxx = 0

        def dfs(root,depth=1):
            if not root:
                self.maxx = max(depth-1,self.maxx)
                return None

            dfs(root.right,depth+1)
            dfs(root.left,depth+1)
        
        dfs(root)
        return self.maxx