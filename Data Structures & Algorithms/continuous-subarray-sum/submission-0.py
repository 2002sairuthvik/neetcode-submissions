class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        Prefix_val=[0]*len(nums)
        for i in range(1,len(nums)):
            Prefix_val[i]=nums[i-1]+Prefix_val[i-1]
        rem_map={0:1}
        curSum=0
        res=0
        for num in nums:
            curSum+=num
            res+=rem_map.get(num%k,0)
            rem_map[num%k]=1+rem_map.get(num%k,0)
        return True if res>0 else False
        