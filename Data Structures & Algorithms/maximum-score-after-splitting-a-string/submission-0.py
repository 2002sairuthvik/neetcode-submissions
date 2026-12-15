class Solution:
    def maxScore(self, s: str) -> int:

        left="0"
        right="1"
        score=0
        for i in range(len(s)):
            score=max(score,s[:i+1].count(left)+s[i+1:].count(right))
        return score