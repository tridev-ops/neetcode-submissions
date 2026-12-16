class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        letter = ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
        res = []

        def dfs(i, s):
            if i == len(digits):
                res.append(s)
                return

            for c in letter[int(digits[i]) - 2]:
                s += c
                dfs(i+1, s)
                s = s[:-1]  

        dfs(0, "")
        return res
