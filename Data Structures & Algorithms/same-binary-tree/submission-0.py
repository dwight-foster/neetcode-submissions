# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        queue1 = [p]
        queue2 = [q]
        while queue1 and queue2:
            root1 = queue1.pop()
            root2 = queue2.pop()
            

            if (bool(root1) ^ bool(root2)) or root1 and root2 and root1.val != root2.val:
                return False
            if root1:
                queue1.append(root1.left)
                queue1.append(root1.right)
            if root2: 
                queue2.append(root2.left)
                queue2.append(root2.right)
        return True