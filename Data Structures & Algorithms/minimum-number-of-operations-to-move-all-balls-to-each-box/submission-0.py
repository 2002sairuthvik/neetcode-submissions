class Solution:
    def minOperations(self, boxes: str) -> List[int]:
        res=[]
        left=[i for i,ch in enumerate(boxes) if ch=="1"]
        for i,ch in enumerate(boxes):
            val=0
            if ch=="1":
                for j in range(len(boxes)):
                    if boxes[j]=="1" and i!=j:
                        val+=abs(i-j)
                #     if boxes[j]=="1":
                #         val+=abs(j-i)
                # for pos in left[:i+1]:
                #     if pos!=0:
                #         val+=abs(i-pos)
            else:
                for j in range(len(boxes)):
                    if boxes[j]=="1" and i!=j:
                        val+=abs(i-j)
                #     if boxes[j]=="1":
                #         val+=abs(j-i)
                # for pos in left[:i+1]:
                #     if pos!=0:
                #         val+=abs(i-pos)
            res.append(val)
        return res

