# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        q = collections.deque()
        q.append(root)

        while (q):
            self.last = None
            qLen = len(q)
            for i in range(qLen):
                n = q.popleft()
                if n:
                    self.last = n.val
                    q.append(n.left)
                    q.append(n.right)
                
            if self.last:
                res.append(self.last)

        return res
        
        