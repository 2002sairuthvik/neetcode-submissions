class Solution:
    def largestGoodInteger(self, num: str) -> str:
        i,j=0,1
        res=[]
        while j<len(num):
            if num[i]==num[j]:
                if j-i+1==3:
                    res.append(num[i:j+1])
                    i=j+1
                    j=j+2
                else:
                    j+=1
            else:
                j+=1
                i=j-1
     
        if len(res)==0:
            return ""
        elif len(res)==1:
            return res[-1]
        else:
            m=max(int(x) for x in res)
            if len(str(m))==1:
                return str(m)*3
            else:
                return str(m)