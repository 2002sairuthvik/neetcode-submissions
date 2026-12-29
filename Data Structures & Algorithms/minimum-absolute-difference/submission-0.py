class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        mad=float('inf')
        arr.sort()
        for i in range(1,len(arr)):
            mad=min(mad,abs(arr[i]-arr[i-1]))
        res=[]
        for i in range(1,len(arr)):
            if abs(arr[i]-arr[i-1])==mad:
                res.append([arr[i-1],arr[i]])
        return res