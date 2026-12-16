class Solution:
    def longestPalindrome(self, s: str) -> int:
        seen=set()
        total=0

        for ch in s:
            if ch in seen:
                seen.remove(ch)
                total+=2
            else:
                seen.add(ch)
        return total+(1 if seen else 0)