class Solution:
    def minSwaps(self, s: str) -> int:
        chars = list(s)
        i, j = 0, len(chars) - 1
        balance = 0  # Tracks net open '[' brackets seen at or before i
        swaps = 0

        while i < j:
            if chars[i] == "[":
                balance += 1
            else:
                balance -= 1

            # Found an unmatched ']' — swap it with the rightmost '['
            if balance < 0:
                while chars[j] != "[":
                    j -= 1
                chars[i], chars[j] = chars[j], chars[i]
                swaps += 1
                balance = 1  # chars[i] is now '['

            i += 1  # Only advance i after processing/swapping chars[i]

        return swaps