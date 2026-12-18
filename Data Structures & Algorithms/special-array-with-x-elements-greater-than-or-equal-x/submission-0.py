class Solution:
    def specialArray(self, nums: List[int]) -> int:
        
        for i in range(len(nums),1,-1):
            x,cnt=i,i
            for num in nums:
                if num>=x:
                    cnt-=1
            
            if cnt==0:
                return x
        return -1