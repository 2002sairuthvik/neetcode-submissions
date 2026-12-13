class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        numCount=Counter(nums)

        return all(count%2==0 for count in numCount.values())