class Solution:
    def minOperations(self, s: str) -> int:
        flips = 0
        for i, ch in enumerate(s):
            if ch != ("0" if i % 2 == 0 else "1"):
                flips += 1
        return min(flips, len(s) - flips)