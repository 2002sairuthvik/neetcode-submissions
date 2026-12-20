from collections import Counter, defaultdict
from itertools import combinations
from typing import List


class Solution:
    def mostVisitedPattern(
        self, username: List[str], timestamp: List[int], website: List[str]
    ) -> List[str]:
        # 1. Sort all events by timestamp and group sites per user
        user_visits = defaultdict(list)
        for _, user, site in sorted(zip(timestamp, username, website)):
            user_visits[user].append(site)

        # 2. Count distinct users per 3-website subsequence
        pattern_counts = Counter()
        for sites in user_visits.values():
            if len(sites) >= 3:
                unique_patterns = set(combinations(sites, 3))
                for pattern in unique_patterns:
                    pattern_counts[pattern] += 1

        # 3. Max count, tie-break by lexicographically smallest tuple
        best_pattern = min(pattern_counts, key=lambda p: (-pattern_counts[p], p))
        return list(best_pattern)