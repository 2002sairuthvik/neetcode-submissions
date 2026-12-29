class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        code=[".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        ch_to_code={}
        for i,c in enumerate("abcdefghijklmnopqrstuvwxyz"):
            ch_to_code[c]=code[i]
        # res=[]
        res=set()
        for w in words:
            code=""
            for c in w:
                code+=ch_to_code[c]
            res.add(code)
        
        # k=Counter(res)
        return len(res)