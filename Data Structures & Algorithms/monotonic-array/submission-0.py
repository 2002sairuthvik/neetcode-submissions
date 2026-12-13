class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        sign=0
        n=len(nums)

        for i in range(1,n):
            if nums[i]>nums[i-1]:
                if sign and sign!= ">":
                    return False
                sign=">"
            elif nums[i]<nums[i-1]:
                if sign and sign != "<":
                    return False
                sign="<"
            else:
                continue
        return True
