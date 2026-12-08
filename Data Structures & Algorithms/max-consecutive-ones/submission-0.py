class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        i,j=0,0
        res=0
        while j<len(nums):
            if nums[j]==1:
                res=max(res,j-i+1)
            else:
                i=j+1
            j+=1
        return res