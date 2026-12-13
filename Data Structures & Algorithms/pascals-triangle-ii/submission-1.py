class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        res=[[1]]
        
        for _ in range(1,rowIndex+1):
            padded=[0]+res[-1]+[0]
            nextRow=[]
            for j in range(len(res[-1])+1):
                nextRow.append(padded[j]+padded[j+1])
            res.append(nextRow)
        return res[rowIndex]
