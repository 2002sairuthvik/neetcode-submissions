class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        sentence=sentence.split()
        if len(sentence)==1:
            for string in sentence:
                return string[0]==string[-1]
        
        sen_map={}
        for string in sentence:
            sen_map[string[0]]=string[-1]
        
        for ch in sen_map:
            if sen_map[ch] not in sen_map:
                return False
            ch=sen_map[ch]
        return True
            