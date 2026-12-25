class Solution:
    def gridGame(self, grid: List[List[int]]) -> int:
        top_sum=sum(grid[0])
        bottom_sum=0
        n=len(grid[0])
        res=float('inf')
        
        for i in range(n):
            top_sum-=grid[0][i]
            second_robot=max(top_sum,bottom_sum)
            res=min(res,second_robot)
            bottom_sum+=grid[1][i]
        return res