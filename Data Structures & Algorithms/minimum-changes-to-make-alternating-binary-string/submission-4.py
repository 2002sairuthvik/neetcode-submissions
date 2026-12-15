class Solution:
    def minOperations(self, s: str) -> int:
        even=0
        odd=0
        if len(s)==1:
            return 0
        fir,sec=s[0],s[1]
        if fir==sec=="0":
            sec="1"
            odd+=1
        elif fir==sec=="1":
            fir="0"
            even+=1
        for i in range(2,len(s)):
            if i%2==0 and s[i]!=fir:
                even+=1
            elif i%2==1 and s[i]!=sec:
                odd+=1

        return min(even+odd, len(s)-(even+odd))