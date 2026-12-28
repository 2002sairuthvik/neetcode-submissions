class Solution:
    def hasAllCodes(self, s: str, k: int) -> bool:
        seen={}
        for i in range(len(s)-k+1):
            seq=s[i:i+k]
            seen[seq]=1+seen.get(seq,0)
        
        for i in range(1<<k):
            bits=f"{i:0{k}b}"
            if bits not in seen:
                return False
        return True