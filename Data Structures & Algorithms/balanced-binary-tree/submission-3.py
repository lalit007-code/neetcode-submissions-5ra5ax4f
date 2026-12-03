# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # height niklana aata hai
        # height dono ma comparison krne ke baad difference 1 se upar ni hona chaiye, kam ho skta hai which means no difference in height
        # print("hi")
        self.isBalanced = True
        def dfs(curr):
            if not curr:
                return 0
            
            left = dfs(curr.left)
            right = dfs(curr.right)
            # print("inside function")

            if abs(right-left) > 1:
                self.isBalanced = False
            
            # print(left,right,"hii")   
            return 1 + max(left,right)
        
        dfs(root)
        return self.isBalanced
                