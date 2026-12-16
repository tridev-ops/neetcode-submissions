class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(o, c, s):
            if n == o and n == c:
                res.append(s)
                return
            if o < n:
                dfs(o+1,c,s+"(")
            if c < o and s:
                dfs(o,c+1,s+")")
        
        dfs(0, 0, "")
        return res