class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        first_occurence={}
        last_occurence={}
        for i,ch in enumerate(s):
            if ch not in first_occurence:
                first_occurence[ch]=i
            last_occurence[ch]=i
        
        total=0
        for ch in first_occurence:
            start,end=first_occurence[ch],last_occurence[ch]
            if end-start>=2:
                total+=len(set(s[start+1:end]))
        return total
        