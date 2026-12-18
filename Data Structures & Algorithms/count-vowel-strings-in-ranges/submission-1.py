class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels=set(['a','e','i','o','u'])
        q=deque(queries)
        res=[]
        while q:
            vals=q.popleft()
            l,r=vals[0],vals[1]
            v=0
            for i in range(l,r+1):
                # if words[i][0]==words[i][-1] and words[i][0] in vowels:
                #     v+=1
                if words[i][0] in vowels and words[i][-1] in vowels:
                    v+=1
            res.append(v)
        return res