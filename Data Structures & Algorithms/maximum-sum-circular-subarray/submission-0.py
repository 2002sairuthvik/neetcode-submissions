class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        globalMax,globalMin=nums[0],nums[0]
        cur_max,cur_min=0,0
        total=0

        for num in nums:
            cur_max=max(num,cur_max+num)
            globalMax=max(globalMax,cur_max)

            cur_min=min(num,cur_min+num)
            globalMin=min(globalMin,cur_min)
            
            total+=num
        
        if globalMax<0:
            return globalMax
        return max(globalMax,total-globalMin)