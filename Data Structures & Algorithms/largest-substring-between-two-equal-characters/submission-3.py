class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        char_map={}
        largest=-1

        for i,ch in enumerate(s):
            if ch in char_map:
                largest=max(largest,i-char_map[ch]-1)
            else:
                char_map[ch]=i
        return largest