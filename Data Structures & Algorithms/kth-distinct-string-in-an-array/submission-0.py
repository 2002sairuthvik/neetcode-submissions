class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        ch_to_count={}
        for ch in arr:
            ch_to_count[ch]=ch_to_count.get(ch,0)+1
        
        idx_ch_map={}
        for idx,ch in enumerate(arr):
            idx_ch_map[(idx,ch)]=ch_to_count[ch]
        
        minHeap=[]
        for (idx,ch),count in idx_ch_map.items():
            if count==1:
                heapq.heappush(minHeap,(idx,ch))
        
        while minHeap:
            idx,ch=heapq.heappop(minHeap)
            if k==1:
                return ch
            else:
                k-=1
        return ""