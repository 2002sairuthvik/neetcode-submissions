class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        res=[[1]]

        for _ in range(numRows-1):
            padded=[0]+res[-1]+[0]
            next_row=[]
            for j in range(len(res[-1])+1):
                next_row.append(padded[j]+padded[j+1])
            res.append(next_row)
        return res
        
        