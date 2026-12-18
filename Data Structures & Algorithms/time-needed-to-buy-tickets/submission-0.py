class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        q=deque(enumerate(tickets))
        time=0
        while q :
            idx,ticket=q.popleft()
            ticket-=1
            time+=1
            if idx==k and ticket==0:
                return time
            elif idx==k and len(q)==0:
                return time+ticket
            if ticket>0:
                q.append((idx,ticket))
            