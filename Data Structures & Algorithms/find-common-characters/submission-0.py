class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        if len(words)==1:
            return words[0].split()
        common=Counter(words[0])
        for i in range(1,len(words)):
            word_map=Counter(words[i])
            common=common&word_map
        res=[]
        for ch in common:
            res.extend([ch]*common[ch])
        
        return res

                    

            
