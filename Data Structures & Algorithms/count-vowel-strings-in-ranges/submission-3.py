class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels=set(['a','e','i','o','u'])
        v_map={}
        for i,word in enumerate(words):
            if word[0] in vowels and word[-1] in vowels:
                v_map[i]=1
            else:
                v_map[i]=0
        res=[]
        for query in queries:
            l,r=query[0],query[1]
            v=0
            for i in range(l,r+1):
                v+=v_map[i]
            res.append(v)
        return res