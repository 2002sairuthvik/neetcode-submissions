class Solution:
    def candy(self, ratings: List[int]) -> int:
        candie = [1]*len(ratings)

        for i in range(1,len(ratings)):
            if ratings[i]>ratings[i-1]:
                candie[i]=candie[i-1]+1
        
        for i in range(len(ratings)-2,-1,-1):
            if ratings[i]>ratings[i+1]:
                candie[i]=max(candie[i],candie[i+1]+1)
        
        return sum(candie)
