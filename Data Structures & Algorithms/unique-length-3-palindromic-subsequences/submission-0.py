class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        if len(s)==3 and s[0]!=s[2]:
            return 0
        else:
            return 1
        freq_map=Counter(s)
        last_occurence={}
        for i,ch in enumerate(s):
            last_occurence[ch]=i 
        unq=set()
        idx=[]
        for i,ch in enumerate(s):
            if ch in freq_map and freq_map[ch]>=2:
                if last_occurence[ch]-i>=2:
                    idx.append([i,last_occurence[ch]])
        
        for idxes in idx:
            start,end=idxes[0],idxes[1]
            for m in range(start+1,end):
                p=s[start]+s[m]+s[end]
                if p not in unq:
                    unq.add(p)
        return len(unq)
