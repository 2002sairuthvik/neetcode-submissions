from collections import defaultdict
import math
class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:
        ratio=defaultdict(int)
        for i in range(len(rectangles)):
            r=rectangles[i][0]/rectangles[i][1]
            ratio[r]=1+ratio.get(r,0)
        res=0
        for c in ratio.values():
            if c>1:
                res+=math.comb(c,2)
        return res
