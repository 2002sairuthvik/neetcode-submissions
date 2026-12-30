class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        w1=Counter(word1)
        w2=Counter(word2)
        if len(w1)==len(w2):
            if Counter(w1.values())==Counter(w2.values()):
                return True
            
            else:
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    if w1[ch]==3 or w2[ch]==3:
                        return True
                return False
        else:
            if len(w1)==1 and len(w2)==1:
                if w1.keys()!=w2.keys():
                    return False
                else:
                    return True
            for ch in "abcdefghijklmnopqrstuvwxyz":
                if w1[ch]==3 or w2[ch]==3:
                    return True
            return False

