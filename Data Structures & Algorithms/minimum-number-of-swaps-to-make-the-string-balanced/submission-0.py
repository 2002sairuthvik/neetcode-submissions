class Solution:
    def minSwaps(self, s: str) -> int:
        stack=[]
        pair={"]":"["}

        for char in s:
            if char == "[":
                stack.append(s)
            elif char in pair:
                if not stack or stack.pop() !=pair[char]:
                    continue
        total_swaps=len(stack)
        return (total_swaps+1)//2
        
        # else:
        #     i,j=0,len(s)-1
        #     while i<j:
        #         if s[i]!=s[j] and (s[i] =="]" and s[j]=='['):
        #             total_swaps-=1
        #         if s[i]=="[":
        #             op+=1
        #         i+=1
        #         j-=1
        #     return total_swaps
