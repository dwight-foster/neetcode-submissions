# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        stack = [root]
        stackSub = [subRoot]
        def dfs(p, q):
            if not p and not q:
                return True
            if not p or not q:
                return False
            if p.val != q.val:
                return False
            return dfs(p.left, q.left) and dfs(p.right, q.right)
        
        while stack and stackSub:
            node = stack.pop()
            if node.val == stackSub[0].val:
                if dfs(node, stackSub[0]):
                    return True
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)

        
        return False

