class Solution:
    def maxDifference(self, s: str) -> int:
        counts=Counter(s)

        odd_freq={k:v for k,v in counts.items() if v%2==1}
        even_freq={k:v for k,v in counts.items() if v%2==0}

        diff=float("-inf")
        for key,val in odd_freq.items():
            ok,ov=key,val
            for key,val in even_freq.items():
                ek,ev=key,val
                o_pos,e_pos=s.index(ok),s.index(ek)
                if o_pos<e_pos:
                    diff=max(diff,ov-ev)
                else:
                    diff=max(diff,ev-ov)
        return diff


