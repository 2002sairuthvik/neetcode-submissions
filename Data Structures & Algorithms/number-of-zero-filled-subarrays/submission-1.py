class Solution:
    def zeroFilledSubarray(self, nums: List[int]) -> int:
        if 0 not in nums:
            return 0
        # i,res=0,0
        # while i<len(nums):
        #     count=0
        #     while i<len(nums) and nums[i]==0:
        #         count+=1
        #         i+=1
        #         res+=count
        #     i+=1
        # return res
        mlen=0
        cur_len=0
        for num in nums:
            if num==0:
                cur_len+=1
                mlen+=cur_len
            else:
                cur_len=0
        return mlen