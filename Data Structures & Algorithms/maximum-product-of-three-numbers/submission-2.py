class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        res=float('-inf')
        # return list(permutations(range(len(nums)),3))
        # # nums.sort()
        # # return nums[-1]*nums[-2]*nums[-3]
        for i,j,k in combinations(range(len(nums)),3):
            product=nums[i]*nums[j]*nums[k]
            res=max(res,product)
        return res