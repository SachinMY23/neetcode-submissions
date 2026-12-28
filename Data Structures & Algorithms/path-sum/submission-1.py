# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        sum= 0
        res= self.pathSum(root, sum, targetSum)
        print(sum)
        return res

    def pathSum(self, root, sum, targetSum):
        if not root:
           return False

        sum += root.val
         
        if root.left is None and root.right is None:
            if sum==targetSum:
              return True
            else:
              sum -= root.val
              return False
        if self.pathSum(root.left, sum, targetSum):
            return True
        if self.pathSum(root.right, sum, targetSum):
            return True

        return False
