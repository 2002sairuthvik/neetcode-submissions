class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:

        def GreaterElement(x):
            if x+1>=len(nums2):
                return -1
            
            for i in range(x+1,len(nums2)):
                if nums2[i]>nums2[x]:
                    return nums2[i]
                else:
                    return -1
            
        i,j=0,0
        res=[]
        while i<len(nums1) and j<len(nums2):
            if nums1[i]==nums2[j]:
                val=GreaterElement(j)
                res.append(val)
                i+=1
                j=0
            else:
                j+=1
        return res