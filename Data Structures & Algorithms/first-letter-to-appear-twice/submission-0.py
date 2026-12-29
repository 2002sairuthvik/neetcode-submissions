class Solution:
    def repeatedCharacter(self, s: str) -> str:
        res=set()
        for ch in s:
            if ch in res:
                return ch
            else:
                res.add(ch)