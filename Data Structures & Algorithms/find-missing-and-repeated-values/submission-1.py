class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        total_cells=len(grid)*len(grid)
        seen=set()
        repeated=-1

        for row in grid:
            for val in row:
                if val in seen:
                    repeated=val
                else:
                    seen.add(val)

        for num in range(1,total_cells+1):
            if num not in seen:
                return[repeated,num]
        
        return[]