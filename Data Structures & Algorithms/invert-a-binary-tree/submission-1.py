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
        if root == None: 
            return None 
            
        def dfs(node): 
            if not node.left and not node.right:
                return 

            placeholder = node.left
            node.left = node.right
            node.right = placeholder 

            if node.left: 
                dfs(node.left)
            if node.right:
                dfs(node.right)

        
        dfs(root) 
        return root 