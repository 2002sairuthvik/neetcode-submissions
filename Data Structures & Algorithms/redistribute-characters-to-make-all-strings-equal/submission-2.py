class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        word_map={}

        for word in words:
            for ch in word:
                word_map[ch]=word_map.get(ch,0)+1
        
        char_len=0
        for val in word_map.values():
            if val%len(words)!=0:
                return False
        return True
        
        # if char_len%len(words)==0:
        #     return True
        # else:
        #     return False
                