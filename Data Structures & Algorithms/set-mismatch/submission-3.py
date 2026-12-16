class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        n = len(nums)
        expected_sum = n * (n + 1) // 2
        expected_sq = n * (n + 1) * (2 * n + 1) // 6

        diff = sum(nums) - expected_sum                  # d - m
        sq_diff = sum(x * x for x in nums) - expected_sq # d^2 - m^2
        sum_dm = sq_diff // diff                         # d + m

        duplicate = (sum_dm + diff) // 2
        missing = (sum_dm - diff) // 2
        return [duplicate, missing]