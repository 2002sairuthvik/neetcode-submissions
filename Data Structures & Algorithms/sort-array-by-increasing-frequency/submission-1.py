class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        freq=Counter(nums)
        heap=[(val,-num)for num,val in freq.items()]
        heapq.heapify(heap)
        res=[]
        while heap:
            val,num=heapq.heappop(heap)
            res.extend([-1*num]*val)
        
        return res