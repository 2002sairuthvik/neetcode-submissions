class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        remainder_map={0:1}
        res=0
        curSum=0
        for num in nums:
            curSum+=num
            rem=curSum%k

            res+=remainder_map.get(rem,0)
            remainder_map[rem]=remainder_map.get(rem,0)+1
        
        return res
