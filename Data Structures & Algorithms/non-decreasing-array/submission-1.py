class Solution:
    def checkPossibility(self, nums: List[int]) -> bool:
        if len(nums)<2:
            return True
        ge=0
        for i in range(len(nums)-1):
            if nums[i]>=nums[i+1]:
                ge+=1
        return ge==1 