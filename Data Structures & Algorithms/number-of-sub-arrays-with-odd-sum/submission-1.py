class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        n = len(arr)
        MOD = 10**9 + 7

        # 1. Build prefix parity array (0 = even, 1 = odd)
        # Include leading 0 for the empty prefix
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = (prefix[i] + arr[i]) % 2

        # 2. Build suffix counts of even and odd prefix parities
        # suffix_even[i] = count of even parities in prefix[i .. n]
        # suffix_odd[i]  = count of odd parities in prefix[i .. n]
        suffix_even = [0] * (n + 2)
        suffix_odd = [0] * (n + 2)

        for i in range(n, -1, -1):
            suffix_even[i] = suffix_even[i + 1] + (1 if prefix[i] == 0 else 0)
            suffix_odd[i] = suffix_odd[i + 1] + (1 if prefix[i] == 1 else 0)

        # 3. For each start parity prefix[i], pair it with opposite parities after i
        res = 0
        for i in range(n):
            if prefix[i] == 0:
                res = (res + suffix_odd[i + 1]) % MOD
            else:
                res = (res + suffix_even[i + 1]) % MOD

        return res