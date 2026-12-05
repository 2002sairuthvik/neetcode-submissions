class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        res=left
        for num in range(left+1,right+1):
            res&=num
        return res