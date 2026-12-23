# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        def dfs(node, depth):
            nonlocal res
            if not node:
                return None
            if len(res) >= depth+1: 
                res[depth].append(node.val)
            else:
                res.append([node.val])
            dfs(node.left, depth+1)
            dfs(node.right, depth+1)
            return 
        dfs(root, 0)
        return res