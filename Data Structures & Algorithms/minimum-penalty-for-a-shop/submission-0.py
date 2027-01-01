class Solution:
    def bestClosingTime(self, customers: str) -> int:
        suffix_Y=[0]*(len(customers)+1)
        for i in range(len(customers)-1,-1,-1):
            if customers[i]=='Y':
                suffix_Y[i]=1+suffix_Y[i+1]
            else:
                suffix_Y[i]=suffix_Y[i+1]
        prefix_N=[0]*(len(customers)+1)
        for i in range(len(customers)):
            if customers[i]=='N':
                prefix_N[i]=1+prefix_N[i-1]
            else:
                prefix_N[i]=prefix_N[i-1]
        penalty=float('inf')
        close_at=float('inf')
        for i in range(len(customers)+1):
            p=suffix_Y[i]+prefix_N[i-1] if i>0 else suffix_Y[i]
            if p<penalty:
                penalty=p
                close_at=i
            elif p==penalty:
                close_at=min(close_at,i)
        return close_at

