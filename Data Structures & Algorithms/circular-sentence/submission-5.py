class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        w=sentence.split(" ")

        for i in range(1,len(w)):
            if w[i][0]!=w[i-1][-1]:
                return False
        return w[0][0]==w[-1][-1]
