class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        counter=Counter(nums)
        res=[]
        for num in counter:
            if counter[num]==2:
                res.append(num)
        
        for num in range(1,len(nums)+1):
            if num not in counter:
                res.append(num)

        return res
        