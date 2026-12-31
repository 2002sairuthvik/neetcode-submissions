class Solution:
    def shiftingLetters(self, s: str, shifts: List[List[int]]) -> str:
        alphabets='abcdefghijklmnopqrstuvwxyz'
        s=list(s)
        sq=deque(shifts)
        while sq:
            start,end,direction = sq.popleft()
            for i in range(start,end+1):
                ch=s[i]
                if direction==1:
                    new_val=(alphabets.index(ch)+1)%26
                    s[i]=alphabets[new_val]
                else:
                    new_val=(alphabets.index(ch)-1)%26
                    s[i]=alphabets[new_val]
        return "".join(s)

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
