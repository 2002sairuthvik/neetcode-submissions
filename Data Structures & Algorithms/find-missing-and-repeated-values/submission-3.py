class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        # m=len(grid)**2
        # expected_sum=m*(m+1)//2
        # expected_sq_sum=m*(m+1)*(2*m+1)//6

        # actual_sum=0
        # actual_sq_sum=0
        # for row in grid:
        #     for val in row:
        #         actual_sum+=val
        #         actual_sq_sum+=val*val
        
        # diff_sum = expected_sum-actual_sum
        # diff_sq=expected_sq_sum-actual_sq_sum
        # sum_ab=diff_sq//diff_sum

        # a = (sum_ab + diff_sum)//2
        # b = (sum_ab - diff_sum)//2
        # return [a,b]
        m = len(grid) ** 2
        expected_sum = m * (m + 1) // 2
        expected_sq_sum = m * (m + 1) * (2 * m + 1) // 6

        actual_sum = 0
        actual_sq_sum = 0
        for row in grid:
            for val in row:
                actual_sum += val
                actual_sq_sum += val * val

        diff_sum = actual_sum - expected_sum          # a - b
        diff_sq = actual_sq_sum - expected_sq_sum     # a^2 - b^2
        sum_ab = diff_sq // diff_sum                  # a + b

        a = (sum_ab + diff_sum) // 2
        b = (sum_ab - diff_sum) // 2
        return [a, b]
