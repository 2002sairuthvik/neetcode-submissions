class Solution:
    def minSwaps(self, s: str) -> int:
        unmatched = 0  # Counts currently unmatched '[' brackets

        for char in s:
            if char == "[":
                unmatched += 1
            elif unmatched > 0:
                unmatched -= 1  # Cancels out a valid '[]' pair

        # Each swap fixes 2 unmatched pairs: ceil(unmatched / 2)
        return (unmatched + 1) // 2