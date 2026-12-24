# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        def postorder(node): 
            if not node:
                return None

            if node.val == p.val or node.val == q.val:
                return node

            L = postorder(node.left)
            R = postorder(node.right)

            if L and R:
                return node
            
            return L or R 
        
        return postorder(root)


