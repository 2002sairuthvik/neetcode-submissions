class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        code=[".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        ch_to_code={}
        for i,c in enumerate("abcdefghijklmnopqrstuvwxyz"):
            ch_to_code[c]=code[i]
        res=[]
        for w in words:
            code=""
            for c in w:
                code+=ch_to_code[c]
            res.append(code)
        
        k=Counter(res)
        return len(k)