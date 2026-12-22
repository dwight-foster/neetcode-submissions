# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        stack1 = [p]
        stack2 = [q]
        while stack1 and stack2:
            root1 = stack1.pop()
            root2 = stack2.pop()
            

            if (bool(root1) ^ bool(root2)) or root1 and root2 and root1.val != root2.val:
                return False
            if root1:
                stack1.append(root1.left)
                stack1.append(root1.right)
            if root2: 
                stack2.append(root2.left)
                stack2.append(root2.right)
        return True