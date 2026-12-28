class Solution:
    def waysToSplitArray(self, nums: List[int]) -> int:
        Pre_arr=[0]*len(nums)
        Suff_arr=[0]*len(nums)
        Pre_arr[0]=nums[0]
        for i in range(1,len(nums)):
            Pre_arr[i]=nums[i]+Pre_arr[i-1]
        
        Suff_arr[-1]=nums[-1]
        for i in range(len(nums)-2,-1,-1):
            Suff_arr[i]=nums[i]+Suff_arr[i+1]
        pos=0
        for i in range(len(nums)-1):
            if Pre_arr[i]==Suff_arr[i+1]:
                pos+=1
        
        return pos