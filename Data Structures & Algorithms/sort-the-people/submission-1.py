class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
       combined=[[h,n] for h,n in (zip(heights,names))]
       combined.sort(key=lambda x:x[0])
       res=[pair[1] for pair in combined[::-1]]
       return res