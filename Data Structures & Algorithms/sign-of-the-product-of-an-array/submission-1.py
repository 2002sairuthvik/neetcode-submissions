class Solution:
    def arraySign(self, nums: List[int]) -> int:
        def signFunc(val):
            if val>0:
                return 1
            elif val<0:
                return -1
            else:
                return 0
        res=1
        for num in nums:
            res*=num
        return signFunc(res)