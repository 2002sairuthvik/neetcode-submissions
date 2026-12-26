from functools import cmp_to_key
class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        buckets=defaultdict(list)
        for num in nums:
            s=str(num)
            buckets[s[0]].append(s)
        
        def compare(a,b):
            if a+b >b+a:
                return -1
            if b+a>a+b:
                return 1
            return 0
        
        res=[]
        for b in range(9,-1,-1):
            key=str(b)
            if key in buckets:
                group=buckets[key]
                if len(group)>1:
                    group.sort(key=cmp_to_key(compare))
                res.extend(group)
        ans="".join(res)
        return "0" if ans[0]=='0' else ans