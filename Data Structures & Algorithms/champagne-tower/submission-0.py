class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:     
        res=[[1]]
        for _ in range(100):
            prev=res[-1]
            row=[1]+[prev[j-1]+prev[j] for j in range(1,len(prev))]+[1]
            res.append(row)
        
        total,remaining,percent=0,0,0
        if poured>0:
            full_glasses=0
            for _ in range(query_row):
                full_glasses+=len(res[query_row])
            total=sum(res[query_row])
            remaining=poured-full_glasses
            if remaining:
                percent=(res[query_row][query_glass]/total)*remaining
                return percent
            else:
                return 0
        else:
            return 0