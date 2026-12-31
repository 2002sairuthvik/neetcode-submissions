class Solution:
    def partitionString(self, s: str) -> int:
        cnt=Counter(s)

        return max(cnt.values())