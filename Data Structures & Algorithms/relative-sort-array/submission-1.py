class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        freq_map={num:0 for num in arr2}
        s=[]
        for num in arr1:
            if num in freq_map:
                freq_map[num]+=1
            else:
                s.append(num)
        
        s.sort()
        res=[num for num,val in freq_map.items() for _ in range(val)]
        res.extend(s)
        return res