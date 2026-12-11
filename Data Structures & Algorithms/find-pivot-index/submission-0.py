class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix_Sum = 0
        suffix_Sum=sum(nums)

        for i in range(len(nums)):
            suffix_Sum-=nums[i]
            if prefix_Sum==suffix_Sum:
                return i
            prefix_Sum+=nums[i]
        return -1
