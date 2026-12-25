class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        p_map={}
        for ch in p:
            p_map[ch]=len(p)
        res=[]
        for i in range(len(s)):
            if s[i] in p and (i+len(p))<=len(s):
                # if i+len(p)>len(s):
                #     break
                c=0
                for ch in p:
                    if ch not in s[i:i+len(p)]:
                        c+=1
                # for j in range(1,len(p)):
                #     if s[i+j] not in p_map:
                        # c+=1
                res.append(i) if c==0 else None 
        return res

