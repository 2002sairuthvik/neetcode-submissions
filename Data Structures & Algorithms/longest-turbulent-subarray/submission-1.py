class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        n = len(arr)
        max_len = 1
        curr_len = 1
        prev_sign = ""  # Tracks comparison between arr[r - 2] and arr[r - 1]

        for r in range(1, n):
            if arr[r - 1] > arr[r]:
                curr_sign = ">"
            elif arr[r - 1] < arr[r]:
                curr_sign = "<"
            else:
                # Equal elements break turbulence completely; restart from arr[r] alone
                curr_len = 1
                prev_sign = ""
                continue

            if curr_sign != prev_sign:
                # Either starting fresh (prev_sign == "") or flipped sign -> extends by 1
                curr_len += 1
            else:
                # Same sign repeated (e.g., 1 < 2 < 3) -> pair (arr[r-1], arr[r]) has length 2
                curr_len = 2

            prev_sign = curr_sign
            max_len = max(max_len, curr_len)

        return max_len