class Solution:
    def minEnd(self, n: int, x: int) -> int:
        res=[x]
        val=x + 1
        while len(res)<n:
            if val & x == x:
                res.append(val)
            val+=1
        return res[-1]
