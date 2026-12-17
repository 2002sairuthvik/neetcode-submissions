class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        common=Counter(words[0])

        for word in words:
            cur_cnt=Counter(word)
            for ch in common:
                common[ch]=min(common[ch],cur_cnt[ch])
        
        res=[]
        for ch in common:
            for i in range(common[ch]):
                res.append(ch)
        return res