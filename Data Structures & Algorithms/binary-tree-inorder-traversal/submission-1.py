# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:


    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        values=[]
        def iOT(root, inorder):
            if root is None:
                if len(inorder)==0:
                    return inorder
                return

            iOT(root.left, inorder)
            inorder.append(root.val)
            iOT(root.right, inorder)
            return inorder

        return iOT(root,values)
        