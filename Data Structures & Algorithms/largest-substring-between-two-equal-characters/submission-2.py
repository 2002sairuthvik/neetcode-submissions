class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        # i,j=0,len(s)-1
        # largest=-1
        # while i<j:
        #     if s[i]==s[j]:
        #         largest=max(largest,j-i-1)
        #         i+=1
        #         j-=1

        #     i+=1
        #     j-=1
        # return largest
        count_map=Counter(s)
        if len(count_map.keys())==len(s):
            return -1
        largest=-1
        for i in range(len(s)):
            for j in range(i,len(s)):
                if s[i]==s[j]:
                    largest=max(largest,j-i-1)
        return largest

                
            