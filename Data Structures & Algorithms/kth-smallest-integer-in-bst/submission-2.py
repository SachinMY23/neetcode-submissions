# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        res= root.val
        pos= 0
        def traverse(root):
            nonlocal pos, res
            if not root: 
                return

            traverse(root.left)
            pos += 1
            if pos==k:
                res= root.val
            traverse(root.right)

        traverse(root)
        return res
        