class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        rank={}
        for i,val in enumerate(sorted(set(arr))):
            rank[val]=i+1
        return [rank[val] for val in arr]