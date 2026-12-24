from collections import defaultdict
import math
class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:
        ratio=defaultdict(int)
        for i in range(len(rectangles)):
            r=rectangles[i][0]/rectangles[i][1]
            if r in ratio:
                ratio[r]+=1
            else:
                ratio[r]=1
        if len(ratio)==len(rectangles):
            return 0
        else:
            return math.comb(max(ratio.values()),2)
