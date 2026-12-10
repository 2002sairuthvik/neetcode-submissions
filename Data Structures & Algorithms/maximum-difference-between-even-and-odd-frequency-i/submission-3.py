class Solution:
    def maxDifference(self, s: str) -> int:
        counts=Counter(s)

        odd_freq={k:v for k,v in counts.items() if v%2==1}
        even_freq={k:v for k,v in counts.items() if v%2==0}

        ok,ov= max(odd_freq.items(),key=lambda item:item[1])
        ek,ev=max(even_freq.items(),key=lambda item:item[1])
        ok_pos = s.index(ok)
        ek_pos = s.index(ek)
        if ok_pos<ek_pos:
            diff = ov-ev
        else:
            diff = ev-ov

        return diff


