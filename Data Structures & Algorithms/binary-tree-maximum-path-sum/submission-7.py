# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.best = float('-inf')
        def dfs(node):
            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)

            total = 0
            if left > 0:
                total += left
            if right > 0:
                total += right
            
            
            self.best = max(self.best, total + node.val)
            
            return max(max(left, right) + node.val, node.val)
        
        dfs(root)
        return self.best