class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        res=float('-inf')
        # return list(permutations(range(len(nums)),3))
        
        # for i,j,k in combinations(range(len(nums)),3):
        #     product=nums[i]*nums[j]*nums[k]
        #     res=max(res,product)
        nums.sort()
        return max(nums[-1]*nums[-2]*nums[-3], nums[0]*nums[1]*nums[-1])