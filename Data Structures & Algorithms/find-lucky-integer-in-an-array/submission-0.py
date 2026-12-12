class Solution:
    def findLucky(self, arr: List[int]) -> int:
        lucky=Counter(arr)

        res=-1
        for num in lucky:
            if lucky[num]==num:
                res=max(res,num)
        return res