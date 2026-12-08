class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        def isSubstring(word1,word2):
            w1,w2=len(word1),len(word2)
            i=0
            while i<=w1-w2:
                if word1[i]==word2[0] and word1[i:i+w2] == word2:
                    return True

                i+=1
            return False

        res=set()
        for i in range(len(words)):
            for j in range(i+1,len(words)):
                if len(words[i])<len(words[j]):
                    if isSubstring(words[j],words[i]):
                        res.add(words[i])
                else:
                    if isSubstring(words[i],words[j]):
                            res.add(words[j])
        return list(res)

        