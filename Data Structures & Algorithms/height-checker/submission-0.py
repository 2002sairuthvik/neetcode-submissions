class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        right_order=sorted(heights)
        res=0
        i,j=0,0
        while i<len(right_order) and j<len(heights):
            if right_order[i]!=heights[j]:
                res+=1
            i+=1
            j+=1
        return res