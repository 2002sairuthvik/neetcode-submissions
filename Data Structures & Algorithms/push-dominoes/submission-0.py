class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        dir_val={'L':-1,'.':0,'R':1}
        val_dir={-1:'L',0:'.',1:'R'}

        dir_l=[]
        for ch in dominoes:
            dir_l.append(dir_val[ch])
        
        for i,val in enumerate(dir_l):
            if val == -1 and i>0:
                if dir_l[i-1]==0:
                    dir_l[i-1]+=val
        i=0
        while i<len(dir_l):
            if dir_l[i]==1 and i+1<len(dir_l)-1:
                if dir_l[i+1]!=dir_l[i]:
                    dir_l[i+1]+=dir_l[i]
                    i+=2
            
            i+=1
        # return dir_l
        return "".join(val_dir[val] for val in dir_l)