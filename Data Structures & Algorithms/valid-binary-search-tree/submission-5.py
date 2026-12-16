# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def validate(n, l, r):
            if not n:
                return True
            if n.val > l and n.val < r:
                return validate(n.left, l, n.val) and validate(n.right, n.val, r)
            else:
                return False

        
        return validate(root, float('-inf'), float('inf'))