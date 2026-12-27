# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        q= deque()
        res= []
        level_res= []
        if root:
            q.append(root)
        
        while(len(q)>0):
            level_res=[]
            for i in range(len(q)):
                val= q.popleft()
                level_res.append(val.val)
                if val.left:
                    q.append(val.left)
                if val.right:
                    q.append(val.right)
            res.append(level_res)

        return res

                

        
        