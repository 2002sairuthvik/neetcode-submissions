from collections import defaultdict
import math
class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:
        ratio={}
        for w,h in rectangles:
            ratio[w/h]=ratio.get(w/h,0)+1
        res=0
        for c in ratio.values():
            if c>1:
                res+=(c*(c-1))//2
        return res