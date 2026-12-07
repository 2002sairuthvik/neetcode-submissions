class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        res_max=-1

        for i in range(len(arr)-1,-1,-1):
            curr=arr[i]
            arr[i]=res_max
            res_max=max(res_max,curr)
        return arr