class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        w1=Counter(word1)
        w2=Counter(word2)

        return Counter(w1.values())==Counter(w2.values())
