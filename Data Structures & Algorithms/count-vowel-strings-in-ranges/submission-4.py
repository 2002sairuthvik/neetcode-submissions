class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels=set(['a','e','i','o','u'])
        v_list=[0]*(len(words))
        for i,word in enumerate(words):
            if word[0] in vowels and word[-1] in vowels:
                v_list[i]=1
            else:
                v_list[i]=0
        res=[]
        for query in queries:
            l,r=query[0],query[1]
            v=sum(v_list[l:r+1])
            res.append(v)
        return res