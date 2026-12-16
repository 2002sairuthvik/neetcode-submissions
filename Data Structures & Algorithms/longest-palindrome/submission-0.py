class Solution:
    def longestPalindrome(self, s: str) -> int:
        s_map={}
        for ch in s:
            s_map[ch]=s_map.get(ch,0)+1
        
        odd_ch,even_ch=0,0
        for ch in s_map:
            if s_map[ch]%2==1:
                odd_ch=max(odd_ch,s_map[ch])
            else:
                even_ch+=s_map[ch]
        
        return even_ch+odd_ch