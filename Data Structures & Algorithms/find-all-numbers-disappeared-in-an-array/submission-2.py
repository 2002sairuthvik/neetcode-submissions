class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        
        for num in nums:
            x=abs(num)-1
            if nums[x]>0:
                nums[x]=-nums[x]

        return [i+1 for i,val in enumerate(nums) if val>0]