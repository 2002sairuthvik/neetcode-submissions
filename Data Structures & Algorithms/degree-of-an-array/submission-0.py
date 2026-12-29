class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        count=Counter(nums)
        first={}
        last={}
        for i,num in enumerate(nums):
            if num not in first:
                first[num]=i
            else:
                last[num]=i
        val=max(v for v in count.values())
        if val>1:
            keys=[k for k in count if count[k]==val]
            res=float('inf')
            for k in keys:
                res=min(res,last[k]-first[k]+1)
            return res
        else:
            return 1