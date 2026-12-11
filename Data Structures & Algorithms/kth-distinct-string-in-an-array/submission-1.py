class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        ch_to_count={}
        for ch in arr:
            ch_to_count[ch]=ch_to_count.get(ch,0)+1
        
        for ch,count in ch_to_count.items():
            if count==1:
                k-=1
                if k==0:
                    return ch
        return ""