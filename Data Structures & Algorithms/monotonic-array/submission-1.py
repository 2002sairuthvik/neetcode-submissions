class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        incr=True
        decr=True

        for i in range(1,len(nums)):
            if nums[i]>nums[i-1]:
                decr=False
            elif nums[i]<nums[i-1]:
                incr=False
            if not incr and not decr:
                return False
        return True