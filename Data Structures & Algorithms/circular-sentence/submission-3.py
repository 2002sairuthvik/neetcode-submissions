class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        sentence=sentence.split(" ")
        if len(sentence)==1:
            for string in sentence:
                return string[0]==string[-1]
        
        sen_map={}
        for string in sentence:
            if len(string)>1:
                sen_map[string[0]]=string[-1]
            else:
                sen_map[string[0]]=""
        visited=set()
        for ch in sen_map:
            if sen_map[ch] in visited:
                return True
            if sen_map[ch] not in sen_map:
                return False
            visited.add(sen_map[ch])
            ch=sen_map[ch]
        return next(iter(sen_map))==next(reversed(sen_map.values()))
            