class Solution:
    def longestPalindrome(self, s: str) -> int:
        s_map={}
        for ch in s:
            s_map[ch]=s_map.get(ch,0)+1
        
        odd_ch=False
        length=0
        for ch in s_map:
            if s_map[ch]%2==0:
                length+=s_map[ch]
            else:
                length+=s_map[ch]-1
                odd_ch=True
        
        return length+(1 if odd_ch else 0)