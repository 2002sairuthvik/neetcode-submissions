class Solution:
    def checkPossibility(self, nums: List[int]) -> bool:
        if len(nums)<2:
            return True
        ge=[]
        for i in range(len(nums)-1):
            if nums[i]>=nums[i+1]:
                ge.append(i)
        
        if len(ge)>=2:
            return False
        else:
            k=ge[0]
            i,j=0,k+1
            while i<k:
                if nums[i]>=nums[j]:
                    return False
                i+=1
            return True
