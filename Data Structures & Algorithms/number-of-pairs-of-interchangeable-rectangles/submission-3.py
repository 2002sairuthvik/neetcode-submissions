from collections import defaultdict
import math
class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:
        ratio = defaultdict(int)
        for i in range(len(rectangles)):
            w, h = rectangles[i][0], rectangles[i][1]
            g = math.gcd(w, h)
            r = (w // g, h // g)  # Exact reduced fraction instead of w / h
            ratio[r] += 1         # defaultdict(int) starts new keys at 0 automatically

        total_pairs = 0
        for count in ratio.values():
            if count > 1:
                total_pairs += math.comb(count, 2)  # Sum across ALL ratio groups

        return total_pairs
