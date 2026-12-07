import bisect
from collections import defaultdict

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        char_indices = defaultdict(list)
        for idx, ch in enumerate(t):
            char_indices[ch].append(idx)
            
        prev_j = -1  # Un-indented so it always initializes even when t is empty
        
        for ch in s:
            pos = bisect.bisect_right(char_indices[ch], prev_j)
            if pos == len(char_indices[ch]):
                return False
            prev_j = char_indices[ch][pos]
            
        return True