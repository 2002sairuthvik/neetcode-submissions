class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        if len(s)<=10:
            return []
        
        l_map={}
        i,j=0,10
        while i<=len(s)-10:
            subseq=s[i:i+j]
            l_map[subseq]=1+l_map.get(subseq,0)
            i+=1
        
        return [key for key,val in l_map.items() if val>=2]