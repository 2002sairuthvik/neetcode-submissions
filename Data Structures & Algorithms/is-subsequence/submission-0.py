class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        seq=Counter(t)

        for c in s:
            if c in seq:
                continue
            else:
                return False
        return True