# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0
        queue = deque([[root, root.val]])
        while queue:
            root, maximum = queue.pop()
            if root.val >= maximum:
                res += 1
            if root.left:
                queue.appendleft([root.left, max(maximum, root.val)])
            if root.right:
                queue.appendleft([root.right, max(maximum, root.val)])

        
        
        return res