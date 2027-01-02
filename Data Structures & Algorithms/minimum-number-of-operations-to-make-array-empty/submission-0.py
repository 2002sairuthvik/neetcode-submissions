class Solution:
    def minOperations(self, nums: List[int]) -> int:
        count=Counter(nums)
        steps=0
        for num in count:
            val=count[num]
            if val>1:
                if val%3==0:
                    steps+=val//3
                elif val%2==0:
                    steps+=val//2
            else:
                return -1
        return steps

