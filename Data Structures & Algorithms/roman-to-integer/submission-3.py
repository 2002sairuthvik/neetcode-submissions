class Solution:
    def romanToInt(self, s: str) -> int:
        romToInt = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        res = 0
        n = len(s)
        res = 0
        prev_val = 0

        for char in reversed(s):
            curr = romToInt[char]
            if curr < prev_val:
                res -= curr
            else:
                res += curr
            prev_val = curr

        return res