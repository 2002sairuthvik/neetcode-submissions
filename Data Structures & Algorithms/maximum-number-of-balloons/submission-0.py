class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        st="balloon"
        res=[]
        for ch in text:
            if ch in st:
                res.append(ch)
        
        return len(res)//len(st)
        