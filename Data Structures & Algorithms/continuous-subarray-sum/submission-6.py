class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        if len(nums)<2:
            return False
        
        res=set()
        curSum=nums[0]
        rem=0
        for num in nums[1:]:
            res.add(rem)
            rem=curSum%k
            curSum+=num
            if curSum%k in res:
                return True
        return False