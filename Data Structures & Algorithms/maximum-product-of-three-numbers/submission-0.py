class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        res=float('-inf')

        for i,j,k in permutations(range(len(nums)),3):
            product=nums[i]*nums[j]*nums[k]
            res=max(res,product)
        return res