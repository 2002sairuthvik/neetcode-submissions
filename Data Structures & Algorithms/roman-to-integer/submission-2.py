class Solution:
    def romanToInt(self, s: str) -> int:
        romToInt = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        res = 0
        n = len(s)

        for i in range(n):
            curr = romToInt[s[i]]
            if i + 1 < n and curr < romToInt[s[i + 1]]:
                res -= curr
            else:
                res += curr

        return res