class Solution:
    def minOperations(self, nums: List[int]) -> int:
        cache={}
        def dfs(n):
            if n<0:
                return float('inf')
            if n in [2,3]:
                return 1
            if n in cache:
                return cache[n]
            cache[n]=1+min(dfs(n-2),dfs(n-3))
            return cache[n]
        count=Counter(nums)
        res=0
        for n,c in count.items():
            op=dfs(c)
            if op==float('inf'):
                return -1
            res+=op
        return res