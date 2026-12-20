class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        
        heap=[]
        for i in range(len(website)-2):
            pattern=website[i:i+3]
            matches=0
            for j in range(i+3,len(website)-2):
                window=website[j:j+3]
                matches=sum(a==b for a,b in zip(pattern,window))
            heap.append((-1*(matches)," ".join(pattern)))
        heapq.heapify(heap)
        final=heap[0][1]
        return final.split(" ")
         
