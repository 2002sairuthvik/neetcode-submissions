class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        minMul,maxMul=float("inf"),0

        i=0
        while i<len(nums):
            j=i+1
            while j<len(nums):
                minMul=min(minMul,nums[i]*nums[j])
                maxMul=max(maxMul,nums[i]*nums[j])
                j+=1
            i+=1
        
        return (maxMul - minMul)