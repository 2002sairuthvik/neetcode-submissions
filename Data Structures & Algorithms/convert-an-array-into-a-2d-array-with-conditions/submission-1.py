class Solution:
    def findMatrix(self, nums: List[int]) -> List[List[int]]:
        
        res=[]
        seen=set()
        for i in range(len(nums)):
            if nums[i] in seen:
                res.append(list(seen))
                seen=set()
            seen.add(nums[i])
                
        if seen:
            res.append(list(seen))
        return res
