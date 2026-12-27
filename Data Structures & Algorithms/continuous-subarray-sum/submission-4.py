class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        # Prefix_val=[0]*len(nums)
        # for i in range(1,len(nums)):
        #     Prefix_val[i]=nums[i-1]+Prefix_val[i-1]
        if len(nums)<2:
            return False
        remainder_map={0:1}
        res=0
        curSum=0
        for num in nums:
            if num!=0:
                curSum+=num 
                rem=curSum%k

                res+=remainder_map.get(rem,0)
                remainder_map[rem]=remainder_map.get(rem,0)+1
        
        return True if res>0 else False
        