class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        res=[]
        suffix_arr=[0]*len(nums)
        for i in range(len(nums)-2,-1,-1):
            suffix_arr[i]=nums[i+1]+suffix_arr[i+1]
        

        prefix=0
        for i in range(len(nums)):
            left_size=i
            right_size=len(nums)-i-1
            res.append(abs(left_size*nums[i]-prefix)+abs(suffix_arr[i]-nums[i]*right_size))
            prefix+=nums[i]
        return res
        