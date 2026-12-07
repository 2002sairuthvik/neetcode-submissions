import bisect
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        char_indices = defaultdict(list)
        for idx, ch in enumerate(t):
            char_indices[ch].append(idx)
            prev_j = -1  # Start before index 0 so index 0 is valid
            
        for ch in s:
            # Find the first index in char_indices[ch] strictly greater than prev_j
            pos = bisect.bisect_right(char_indices[ch], prev_j)
            
            # If pos reaches the end of the list, no valid index exists after prev_j
            if pos == len(char_indices[ch]):
                return False
                
            # Update prev_j to the matched index in t
            prev_j = char_indices[ch][pos]
            
        return True