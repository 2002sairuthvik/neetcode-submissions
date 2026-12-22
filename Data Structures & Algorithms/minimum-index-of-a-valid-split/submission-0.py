class Solution:
    def minimumIndex(self, nums: List[int]) -> int:
        count_map=Counter(nums)
        dominant=0
        n=len(nums)
        for num in count_map:
            if count_map[num]>=n//2:
                dominant=num
        
        Prefix=[0]*(n+1)
        val=0
        for i,num in enumerate(nums):
            if num==dominant:
                val+=1
            Prefix[i]=val
        
        Suffix=[0]*(n+1)
        val=0
        for i in range(n-1,-1,-1):
            if nums[i]==dominant:
                val+=1
            Suffix[i]=val
        
        for i in range(n):
            if (i+1)//2<Prefix[i] and (n-(i+1))//2<Suffix[i+1] :
                return i
        return -1
        