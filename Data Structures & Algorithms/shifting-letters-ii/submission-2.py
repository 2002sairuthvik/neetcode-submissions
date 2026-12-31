class Solution:
    def shiftingLetters(self, s: str, shifts: List[List[int]]) -> str:
        alphabets='abcdefghijklmnopqrstuvwxyz'
        s=list(s)
        diff=[0]*(len(s)+1)
        for start,end,direction in shifts:
                delta=+1 if direction==1 else -1
                diff[start]+=delta
                diff[end+1]-=delta
        res=[]
        cur_shift=0
        for i,ch in enumerate(s):
            cur_shift+=diff[i]
            idx=(ord(ch)-ord('a')+cur_shift)%26
            res.append(chr(idx+ord('a')))

        return "".join(res)
        # sq=deque(shifts)
        # while sq:
        #     start,end,direction = sq.popleft()
        #     for i in range(start,end+1):
        #         ch=s[i]
        #         if direction==1:
        #             new_val=(alphabets.index(ch)+1)%26
        #             s[i]=alphabets[new_val]
        #         else:
        #             new_val=(alphabets.index(ch)-1)%26
        #             s[i]=alphabets[new_val]
        # return "".join(s)

        # for start,end,direction in shifts:
        #     for i in range(start,end+1):
        #         ch=s[i]
        #         if direction==1:
        #             new_val=(alphabets.index(ch)+1)%26
        #             s[i]=alphabets[new_val]
        #         else:
        #             new_val=(alphabets.index(ch)-1)%26
        #             s[i]=alphabets[new_val]
        # return "".join(s)
