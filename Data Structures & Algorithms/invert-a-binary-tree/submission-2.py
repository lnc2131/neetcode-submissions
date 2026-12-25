# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

    #preorder, inorder and postorder traversal 
    #preorder is NLR, inorder is LNR, postorver is LRN 
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        def dfs(node): 
            if not node: 
                return None
            node.left, node.right = node.right, node.left 
            dfs(node.left) 
            dfs(node.right) 
        
        dfs(root) 
        return root 
