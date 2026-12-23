class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        prefix_Sum=0
        odd_count,even_count=0,0
        res=0
        MOD = 10**9 +7
        for n in arr:
            prefix_Sum+=n
            if prefix_Sum%2 :
                #odd_count
                res+=1 + even_count
                odd_count+=1
            else:
                #even_count
                res+=odd_count
                even_count+=1
        return (res)%MOD
            
                