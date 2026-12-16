# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        q = collections.deque()
        q.append(root)

        while (q):
            lvl = []
            qLen = len(q)
            for i in range(qLen):
                n = q.popleft()
                if n:
                    lvl.append(n.val)
                    q.append(n.left)
                    q.append(n.right)
                
            if lvl:
                res.append(lvl)

        print(res)
        return res
