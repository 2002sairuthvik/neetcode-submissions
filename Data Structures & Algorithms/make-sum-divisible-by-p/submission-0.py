class Solution:
    def minSubarray(self, nums: List[int], p: int) -> int:
        total_sum=sum(nums)
        prefix_map={0:1}
        res=float("inf")
        curSum=0
        if total_sum%p ==0:
            return 0
        val=total_sum%p
        idx=nums.index(val) if val in nums else -1
        if idx>0:
            return 1
        else:
            for n in nums:
                curSum +=n
                diff = curSum-val
                if diff in prefix_map:
                    res=min(res,1+prefix_map[diff])
                prefix_map[curSum]=1+prefix_map.get(curSum,0)

            return res 
                
