class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        if not arr:
            return arr
        if len(arr)==1:
            return [1]
        
        min_heap=[]
        for i,num in enumerate(arr):
            heapq.heappush(min_heap,(num,i))
        
        res=[1]*len(arr)
        nums=min(arr)
        rank=1
        while min_heap:
            val,idx=heapq.heappop(min_heap)
            if val>nums:
                res[idx]=rank+1
                rank+=1
            elif val==nums:
                res[idx]=rank
            nums=val
        return res