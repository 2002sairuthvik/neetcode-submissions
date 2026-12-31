class Solution:
    def wordSubsets(self, words1: List[str], words2: List[str]) -> List[str]:
        w2=Counter()
        for word in words2:
            w2 |= Counter(word)
        res=[]
        for word in words1:
            w1=Counter(word)
            match=True
            for ch in w2:
                if not w1[ch]>=w2[ch]:
                    match=False
                    break
            if match:
                res.append(word)
        return res