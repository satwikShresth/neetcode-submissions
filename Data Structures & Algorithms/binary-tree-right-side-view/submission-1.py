# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import defaultdict

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        tt = defaultdict(list)
        lvls = []

        def dfs(root,lvl=1):
            if not root:
                return
            
            if len(lvls) < lvl:
                lvls.append(0)
                
            lvls[lvl-1] = root.val

            dfs(root.left,lvl+1)
            dfs(root.right,lvl+1)

        dfs(root)
        return lvls