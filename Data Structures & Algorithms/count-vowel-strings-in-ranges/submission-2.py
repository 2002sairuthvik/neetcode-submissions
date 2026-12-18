class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels=set(['a','e','i','o','u'])
        # q=deque(queries)
        res=[]
        for query in queries:
            l,r=query[0],query[1]
            v=0
            for i in range(l,r+1):
                if words[i][0] in vowels and words[i][-1] in vowels:
                    v+=1
            res.append(v)
        return res