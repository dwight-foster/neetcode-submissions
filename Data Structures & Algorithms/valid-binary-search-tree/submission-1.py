# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        res = []
        def dfs(node):
            if not node:
                return None
            dfs(node.left)
            res.append(node.val)
            dfs(node.right)
        dfs(root)
        past_m = float("-inf")
        for val in res:
            if val <= past_m:
                return False
            past_m = val
        return True