class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        n = len(piles)
        # dp[r] stores net advantage for subarray [l..r] as l moves backward from n-1 to 0
        dp = piles[:]

        for l in range(n - 2, -1, -1):
            for r in range(l + 1, n):
                # dp[r] (before overwrite) is dp[l+1][r]; dp[r-1] (already updated) is dp[l][r-1]
                dp[r] = max(piles[l] - dp[r], piles[r] - dp[r - 1])

        return dp[n - 1] > 0