class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        w1=Counter(word1)
        w2=Counter(word2)
        
        for ch in set(word1) | set(word2):
            if abs(w1[ch]-w2[ch])>3:
                return False
        return True
        
           
            

