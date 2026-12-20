class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        i=0
        match=0
        heap=[]
        while i<= (len(website)-3):
            pattern=website[:i+3]
            j=i+3
            while j<j+3 and j<len(website):
                if pattern[i]==website[j]:
                    i+=1
                    j+=1
                    match+=1
                else:
                    j+=1
            heap.append((-1*(match)," ".join(pattern)))
            i+=1
            j+=1
        heapq.heapify(heap)
        final=heap[0][1]
        return final.split(" ")
         
