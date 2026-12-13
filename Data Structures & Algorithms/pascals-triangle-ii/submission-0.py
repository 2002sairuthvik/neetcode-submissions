class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        res=[]
        numRows=rowIndex
        for i in range(numRows+1):
            row=[1]*(i+1)
            for j in range(1,i):
                row[j]=res[i-1][j-1]+res[i-1][j]
            res.append(row)
        return res[rowIndex]