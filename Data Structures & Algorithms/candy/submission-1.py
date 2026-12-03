class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)
        total = 1
        i = 1

        while i < n:
            if ratings[i] == ratings[i - 1]:
                total += 1
                i += 1
                continue

            # Measure strictly increasing peak slope
            peak = 1
            while i < n and ratings[i] > ratings[i - 1]:
                peak += 1
                total += peak
                i += 1

            # Measure strictly decreasing valley slope
            valley = 1
            while i < n and ratings[i] < ratings[i - 1]:
                total += valley
                valley += 1
                i += 1

            # If descending slope is longer than ascending slope, bump the shared peak
            if valley > peak:
                total += valley - peak

        return total