class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        seen=set()
        res=[]
        m,n=len(str1),len(str2)
        if m<n:
            str1,str2=str2,str1
        
        for i in range(len(str2)):
            if str1[i]!=str2[i]:
                return ""
        
        for s in str2:
            if s in seen:
                break
            seen.add(s)
            res.append(s)
        
        return "".join(res)
