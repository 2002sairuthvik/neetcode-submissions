class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if len(nums)>1:
            for i in range(len(nums)):
                curr=nums[i]
                left=nums[i-1] if i-1>=0 else float('inf')
                right = nums[i + 1] if i + 1 < len(nums) else (float('inf') if len(nums) % 2 else float('-inf'))
                if i%2==0:
                    if curr<=left and curr<=right:
                        continue
                    else:
                        nums[i],nums[i+1]=nums[i+1],nums[i]
                else:
                    if left<=curr and curr>=right:
                        continue
                    else:
                        nums[i],nums[i+1]=nums[i+1],nums[i]

                    
