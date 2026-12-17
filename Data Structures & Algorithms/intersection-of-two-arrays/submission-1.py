class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        counter=Counter(nums1)
        nums2=list(set(nums2))
        res=[]
        for num in nums2:
            if num in counter:
                res.append(num)
        return res
        