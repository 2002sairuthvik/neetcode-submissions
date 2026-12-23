class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        MOD = 10**9 + 7
        even_cnt = 1  # Empty prefix sum 0 is even
        odd_cnt = 0
        cur_parity = 0

        for num in arr:
            cur_parity = (cur_parity + num) % 2
            if cur_parity == 0:
                even_cnt += 1
            else:
                odd_cnt += 1

        return (even_cnt * odd_cnt) % MOD