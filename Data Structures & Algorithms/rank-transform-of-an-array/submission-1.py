class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        if len(arr)==1:
            if not arr:
                return arr
            else:
                return [1]
        arr_to_idx=defaultdict(list)
        for i,num in enumerate(arr):
            arr_to_idx[num].append(i)
        sort_array=sorted(arr)
        ranks=[1]*len(arr)
        res=[1]*len(arr)
        for i in range(1,len(arr)):
            if sort_array[i]>sort_array[i-1]:
                ranks[i]=ranks[i-1]+1
            elif sort_array[i]==sort_array[i-1]:
                ranks[i]=ranks[i-1]
        for i,num in enumerate(sort_array):
            vals=arr_to_idx[num]
            if len(vals)==1:
                idx=vals[-1]
                res[idx]=ranks[i]
            elif len(vals)>1:
                idx=vals.pop()
                res[idx]=ranks[i]
        return res

                
        