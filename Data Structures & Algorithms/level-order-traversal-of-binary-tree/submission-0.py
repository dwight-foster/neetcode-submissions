# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        queue = deque([[root, 0]])
        sublist = [[root.val]]
        while queue:
            node, level = queue.popleft()
            if node.left:
                queue.append([node.left, level+1])
                if len(sublist) == level + 2:
                    sublist[level+1].append(node.left.val)
                else:
                    sublist.append([node.left.val])
            if node.right:
                queue.append([node.right, level+1])
                if len(sublist) == level + 2:
                    sublist[level+1].append(node.right.val)
                else:
                    sublist.append([node.right.val])

        return sublist