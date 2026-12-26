class Solution:
    def strStr(self, haystack: str, needle: str) -> int:

        n_map=Counter(needle)
        h_map=Counter(haystack[:len(needle)])
        l=0
        if n_map==h_map:
            return l
        for r in range(len(needle),len(haystack)):
            h_map[haystack[r]]+=1
            h_map[haystack[l]]-=1
            if h_map[haystack[l]]==0:
                h_map.pop(haystack[l])
            l+=1
            if h_map==n_map:
                return l
        return -1
            