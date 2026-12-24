# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        #what type of travers

        def post_order(node): 
            if not node:
                return None
            
            post_order(node.left)
            post_order(node.right) 
            node.left, node.right = node.right, node.left

        post_order(root)
        return root

