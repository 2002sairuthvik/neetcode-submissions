class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        
        seen=set(allowed)
        res=0
        for w in words:
            consistent=True
            for ch in w:
                if ch not in seen:
                    consistent=False
                    break
            if consistent:
                res+=1
        return res
                