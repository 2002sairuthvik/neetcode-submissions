class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        n1_s=set(nums1)
        n2_s=set(nums2)
        res=[]
        only1=list(n1_s-n2_s)
        only2=list(n2_s-n1_s)
        res=[only1,only2]
        # for num in nums1:
        #     sublist1=[]
        #     if num not in n2_s:
        #         sublist1.append(num)
        # res.append(sublist1)
        # for num in nums2:
        #     sublist2=[]
        #     if num not in n1_s:
        #         sublist2.append(num)
        # res.append(sublist2)
        return res