class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        res={}

        for i in range(len(s)):
            ch=t[i]
            if s[i] in res:
                if ch!=res[s[i]]:
                    return False
            else :
                if ch in res.values():
                    return False
            res[s[i]]=ch
        return True
        