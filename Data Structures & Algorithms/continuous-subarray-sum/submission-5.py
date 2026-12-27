class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        # Prefix_val=[0]*len(nums)
        # for i in range(1,len(nums)):
        #     Prefix_val[i]=nums[i-1]+Prefix_val[i-1]
        if len(nums)<2:
            return False
        remainder_to_map={0:-1}
        res=0
        curSum=0
        for i,num in enumerate(nums):
            curSum+=num
            rem=curSum%k
            if rem not in remainder_to_map:
                remainder_to_map[rem]=i
            elif i-remainder_to_map[rem]>=2:
                return True
        return False