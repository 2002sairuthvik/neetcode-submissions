class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        nums=sorted(nums)

        if len(nums)%2 !=0:
            return False
        for i in range(1,len(nums),2):
            if nums[i]!=nums[i-1]:
                return False
        return True
