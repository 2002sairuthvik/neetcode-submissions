class Solution:
    def minOperations(self, s: str) -> int:
        even=0
        odd=0
        if len(s)==1:
            return 0
        if len(s)==2:
            if s[0]!=s[-1]:
                return 0
            else:
                return 1
        for i in range(len(s)):
            if i%2==0 and s[i]!="0":
                even+=1
            elif i%2==1 and s[i]!="1":
                odd+=1
        return even+odd