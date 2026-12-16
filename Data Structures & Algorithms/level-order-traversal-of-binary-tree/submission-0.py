# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = [root]
        res = []

        while (q):
            lvl = []
            qLen = len(q)
            for i in range(qLen):
                n = q.pop(0)
                if n:
                    lvl.append(n.val)
                    q.append(n.left)
                    q.append(n.right)
                
            if lvl:
                res.append(lvl)

        print(res)
        return res
