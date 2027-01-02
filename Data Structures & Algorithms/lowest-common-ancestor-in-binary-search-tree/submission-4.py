# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        self.lowest = None

        def dfs(node):
            if not node or self.lowest:
                return
            
            if node.val >= min(p.val, q.val) and node.val <= max(p.val, q.val):
                self.lowest = node
            
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return self.lowest
