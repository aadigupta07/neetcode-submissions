# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def isSame(p, q):
            if not p or not q:
                return p == q
            
            if p.val != q.val:
                return False
            
            return isSame(p.left, q.left) and isSame(p.right, q.right)
        
        self.subtree = False
        def dfs(node, sub):
            if self.subtree:
                return
            
            if isSame(node, sub):
                self.subtree = True
            
            if node.left:
                dfs(node.left, sub)
            
            if node.right:
                dfs(node.right, sub)
        
        dfs(root, subRoot)
        return self.subtree
            

