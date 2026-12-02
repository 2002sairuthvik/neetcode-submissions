class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        n=len(s)
        if s[-1]=="1":
            return False
        dp=[False]*(len(s)) 
        dp[0]=True
        farthest=0
        for i in range(1,len(s)):
            if i>=minJump and dp[i-minJump]:
                farthest+=1
            if i>maxJump and dp[i-maxJump-1]:
                farthest-=1
            
            dp[i]=(s[i]=="0" and farthest>0)
        return dp[len(s)-1]
