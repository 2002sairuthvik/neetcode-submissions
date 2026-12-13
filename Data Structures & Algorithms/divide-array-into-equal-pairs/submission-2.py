class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        pair=set()
        for num in nums:
            if num in pair:
                pair.remove(num)
            else:
                pair.add(num)
        
        return len(pair)==0