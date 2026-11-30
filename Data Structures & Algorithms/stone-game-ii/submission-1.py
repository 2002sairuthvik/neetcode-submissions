class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        n = len(piles)

        # suffix_sum[i] = total stones from index i to n - 1
        suffix_sum = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix_sum[i] = suffix_sum[i + 1] + piles[i]

        memo = {}

        def dfs(i: int, m: int) -> int:
            # If we can take all remaining piles, taking all is strictly optimal
            if i + 2 * m >= n:
                return suffix_sum[i]
            if (i, m) in memo:
                return memo[(i, m)]

            best = 0
            for x in range(1, 2 * m + 1):
                # Opponent gets dfs(i + x, max(m, x)) out of suffix_sum[i + x],
                # so current player gets everything else in suffix_sum[i]
                opponent_score = dfs(i + x, max(m, x))
                best = max(best, suffix_sum[i] - opponent_score)

            memo[(i, m)] = best
            return best

        return dfs(0, 1)