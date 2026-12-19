class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        freq_map={K:0 for K in arr2}
        s=[]
        for num in arr1:
            if num not in freq_map:
                s.append(num)
            else:
                freq_map[num]+=1
        
        res=[num for num,val in freq_map.items() for _ in range(val)]
        res.extend(sorted(s))
        return res