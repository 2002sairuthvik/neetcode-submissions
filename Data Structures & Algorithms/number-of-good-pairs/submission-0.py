class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        adj=defaultdict(list)

        for i,num in enumerate(nums): 
            adj[num].append(i)
        
        Idpairs=0
        for v in adj.values():
            if len(v)>=2:
                Idpairs+=(len(v))*(len(v)-1) // 2
        return Idpairs