class Solution:
    def minOperations(self, nums: List[int]) -> int:
        count=Counter(nums)
        steps=0
        for num in count:
            val=count[num]
            if val>1:
                steps+=math.ceil(val/3)
            else:
                return -1
        return steps

