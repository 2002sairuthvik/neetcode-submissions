class Solution:
    def minimumIndex(self, nums: List[int]) -> int:
        dominant=0
        votes=0
        for num in nums:
            if votes==0:
                dominant=num
            votes+= 1 if dominant==num else -1
        
        total_count=nums.count(dominant)

        left_count=0
        for i in range(len(nums)-1):
            if nums[i]==dominant:
                left_count+=1 
            right_count= total_count-left_count

            left_len=i+1
            right_len=len(nums)-left_len
            if left_count*2>left_len and right_count*2>right_len:
                return i
        return -1


        