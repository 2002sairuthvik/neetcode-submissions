class Solution:
    def findLucky(self, arr: List[int]) -> int:
        n=len(arr)
        N=n//2
        lucky=Counter(arr)

        while N>0:
            if N in lucky and lucky[N]==N:
                return N
            N-=1
        return N if N>0 else -1