class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        st=Counter("balloon")
        textMap=Counter(text)
        res=len(text)
        for ch in st:
            res=min(res,textMap[ch]//st[ch])
        
        return res
        