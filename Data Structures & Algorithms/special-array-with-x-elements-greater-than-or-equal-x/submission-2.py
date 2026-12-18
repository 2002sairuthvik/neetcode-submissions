class Solution:
    def specialArray(self, nums: List[int]) -> int:
        l,r=1,len(nums)
        while l<=r:
            m=(l+r)//2
            val=sum(1 for num in nums if num>=m)
            if val==m:
                return m
            elif val>m:
                l=m+1
            else:
                r=m-1
        return -1

