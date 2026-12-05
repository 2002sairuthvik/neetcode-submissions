class Solution:
    def romanToInt(self, s: str) -> int:
        s=[char for char in s]
        romToInt = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        it=[]
        for char in s[::-1]:
            it.append(romToInt[char])
        res=it[0]
        for i in range(1,len(s)):
            if it[i]<it[i-1]:
                res-=it[i]
            else:
                res+=it[i]
        return res