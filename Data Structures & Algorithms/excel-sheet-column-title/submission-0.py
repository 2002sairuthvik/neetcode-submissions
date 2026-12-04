class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        caps = {i:chr(ord('A')+i) for i in range(26)}
        res=[]
        while columnNumber>0:
            columnNumber,rem = divmod(columnNumber-1,26)
            res.append(caps[rem])
        return "".join(reversed(res))