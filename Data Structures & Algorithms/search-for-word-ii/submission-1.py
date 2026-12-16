class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

    def insert(self, word: str) -> None:
        cur = self
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.endOfWord = True


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            root.insert(word)

        res, visited = set(), set()

        def dfs(r, c, node, word):
            if (
                r < 0
                or c < 0
                or r >= len(board)
                or c >= len(board[0])
                or (r, c) in visited
                or board[r][c] not in node.children
            ):
                return False

            node = node.children[board[r][c]]
            word += board[r][c]
            visited.add((r, c))
            dfs(r + 1, c, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r, c - 1, node, word)
            visited.remove((r, c))

            if node.endOfWord:
                res.add(word)

        for r in range(len(board)):
            for c in range(len(board[0])):
                dfs(r, c, root, "")

        return list(res)
