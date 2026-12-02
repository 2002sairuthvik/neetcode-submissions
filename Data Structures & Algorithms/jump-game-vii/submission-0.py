class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        if s[-1]=="1":
            return False
        n=len(s)

        queue=deque([0])
        farthest=0

        while queue:
            cur = queue.popleft()
            start=max(cur+minJump,farthest+1)
            end = max(cur+maxJump,n-1)

            for j in range(start,end+1):
                if s[j]==0:
                    if j==n-1:
                        return True
                    queue.append(j)
            
            farthest=max(farthest,end)
        return False