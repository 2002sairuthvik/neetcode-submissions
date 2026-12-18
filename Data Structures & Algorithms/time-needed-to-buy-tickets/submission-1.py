class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        time=0
        target=tickets[k]

        for i ,num in enumerate(tickets):
            if i<=k:
                time+=min(tickets[i],target)
            else:
                time+=min(tickets[i],target-1)
            
        return time