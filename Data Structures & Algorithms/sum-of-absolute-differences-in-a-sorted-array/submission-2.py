class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        res=[]
        total=sum(nums)

        left=0
        for i in range(len(nums)):
            right=total-left-nums[i]
            left_size=i
            right_size=len(nums)-i-1
            res.append(abs(left_size*nums[i]-left)+abs(right-nums[i]*right_size))
            left+=nums[i]
        return res