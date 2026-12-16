class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for st in strs:
            s += "\s" + st
        return s

    def decode(self, s: str) -> List[str]:
        return s.split("\s")[1:]
