class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        inc = dec = 1
        max_len = 1

        for i in range(1, len(arr)):
            if arr[i - 1] < arr[i]:
                inc, dec = dec + 1, 1
            elif arr[i - 1] > arr[i]:
                dec, inc = inc + 1, 1
            else:
                inc = dec = 1
            max_len = max(max_len, inc, dec)

        return max_len