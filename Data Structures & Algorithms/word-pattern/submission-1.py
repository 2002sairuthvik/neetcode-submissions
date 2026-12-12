class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s=s.split()
        ch_to_word={}
        i,j=0,0
        if len(pattern)!=len(s):
            return False
        while i<len(pattern) and j<len(s):
            ch=pattern[i]
            word=s[j]
            if ch in ch_to_word:
                if ch_to_word[ch]!=word:
                    return False
            ch_to_word[ch]=word
            i+=1
            j+=1
        return True