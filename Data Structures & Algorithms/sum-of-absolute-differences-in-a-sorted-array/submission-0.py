class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        res=[0]*len(nums)
        suffix_arr=[0]*len(nums)
        for i in range(len(nums)-2,-1,-1):
            suffix_arr[i]=nums[i+1]+suffix_arr[i+1]
        

        prefix=0
        for i in range(len(nums)):
            res[i]=abs(len(nums[:i])*nums[i]-prefix)+abs(suffix_arr[i]-nums[i]*len(nums[i+1:]))
            prefix+=nums[i]
        return res
        