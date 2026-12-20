class Solution:
    def customSortString(self, order: str, s: str) -> str:
        order_map={ch:0 for ch in order}
        rest=[]
        for ch in s:
            if ch not in order_map:
                rest.append(ch)
            else:
                order_map[ch]+=1
        n="".join(rest)
        res="".join(ch * val for ch,val in order_map.items())
        return res+n
