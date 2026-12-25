class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        p_map={}
        for ch in p:
            p_map[ch]=len(p)
        res=[]
        for i in range(len(s)):
            if s[i] in p:
                if i+len(p)>len(s):
                    break
                for j in range(1,len(p)):
                    if s[i+j] not in p_map:
                        break
                res.append(i)
        return res

