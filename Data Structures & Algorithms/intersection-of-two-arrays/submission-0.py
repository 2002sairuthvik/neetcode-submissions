class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        seen_nums1=(set(nums1))
        nums2=list(set(nums2))
        res=[]
        for num in nums2:
            if num in seen_nums1:
                res.append(num)
        return res
