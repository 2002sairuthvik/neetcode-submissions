from _heapq import heapify
class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        heap=list(zip(heights,names))
        heapq.heapify(heap)
        res=[]
        while heap:
            height,name=heapq.heappop(heap)
            res.append(name)
        return res[::-1] 