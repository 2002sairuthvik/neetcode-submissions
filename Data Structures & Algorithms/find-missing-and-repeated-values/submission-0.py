class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n=len(grid)
        n=n*n

        flat=[val for row in grid for val in row]
        res=[]
        seen=set()
        for val in flat:
            if val in seen:
                res.append(val)
            else:
                seen.add(val)
        
        for val in range(1,n+1):
            if val not in seen:
                res.append(val)
        
        return res