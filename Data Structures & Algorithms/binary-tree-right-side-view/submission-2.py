# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        queue = deque([[root, 1]])
        curLevel = 0
        res = []
        while queue:
            node, level = queue.pop()
            if level > curLevel:
                curLevel = level
                res.append(node.val)
            
            if node.right:
                queue.appendleft([node.right, level+1])
            if node.left:
                queue.appendleft([node.left, level+1])

        return res