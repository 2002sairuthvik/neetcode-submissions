class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        fi_oc=defaultdict(list)
        for i in range(len(haystack)-len(needle)+1):
            key=haystack[i:i+len(needle)]
            if key in fi_oc:
                fi_oc[key].append(i)
            else:
                fi_oc[key].append(i)
        if needle in fi_oc:
            return fi_oc[needle][0]
        else:
            return -1