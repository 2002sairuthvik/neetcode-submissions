class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p)>len(s):
            return []
        p_count=Counter(p)
        s_count=Counter(s[:len(p)])
        res=[0] if p_count==s_count else []

        for i in range(len(p),len(s)):
            s_count[s[i]]+=1
            left_char=s[i-len(p)]

            s_count[left_char]-=1
            if s_count[left_char]==0:
                del s_count[left_char]
            
            res.append(i-len(p)+1) if s_count==p_count else None
        return res