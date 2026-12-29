class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:

        words1=s1.split(" ")
        words2=s2.split(" ")
        s1_c=Counter(words1)
        s2_c=Counter(words2)
        res=[]
        for s in words1:
            if s in s1_c and s1_c[s]==1:
                if s not in s2_c:
                    res.append(s)
        for s in words2:
            if s in s2_c and s2_c[s]==1:
                if s not in s1_c:
                    res.append(s)
        return res