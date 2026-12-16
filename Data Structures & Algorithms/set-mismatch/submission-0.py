class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        
        for i in range(1,len(nums)):
            if (nums[i-1]&nums[i])!=0:
                nums[i]=nums[i-1]+1
                return [nums[i-1],nums[i]]

        