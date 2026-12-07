class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        
        def greatest(i):
            if i>=len(arr):
                return -1
            return max(arr[i:])
        
        res=[]
        for i in range(len(arr)):
            g_num=greatest(i+1)
            res.append(g_num)
        return res