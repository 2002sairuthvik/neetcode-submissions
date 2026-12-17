class Solution:
    def firstUniqChar(self, s: str) -> int:
        adj=defaultdict(list)
        for i,ch in enumerate(s):
            adj[ch].append(i)
        
        for val in adj.values():
            if len(val)==1:
                return val[0]
        return -1