class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        right_end = float('inf') if len(nums) % 2 else float('-inf')
        if len(nums)>1:
            for i in range(len(nums)):
                curr=nums[i]
                left=nums[i-1] if i-1>=0 else float('inf')
                right = nums[i + 1] if i + 1 < len(nums) else right_end
                
                if i + 1 < len(nums) and ((i % 2 == 0 and not (curr <= left and curr <= right)) or(i % 2 != 0 and not (left <= curr and curr >= right))):

                    nums[i], nums[i + 1] = nums[i + 1], nums[i]
                    
