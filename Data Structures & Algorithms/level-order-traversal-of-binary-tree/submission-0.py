# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import  defaultdict
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        lvls = defaultdict(list)

        def dfs(root,lvl=1):
            if not root:
                return

            lvls[lvl].append(root.val)

            l = dfs(root.left,lvl+1)
            r = dfs(root.right,lvl+1)


        dfs(root)
        return list(lvls.values())