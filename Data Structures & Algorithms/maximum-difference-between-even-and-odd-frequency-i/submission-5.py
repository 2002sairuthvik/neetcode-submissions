class Solution:
    def maxDifference(self, s: str) -> int:
        counts=Counter(s)

        odd_freq={k:v for k,v in counts.items() if v%2==1}
        even_freq={k:v for k,v in counts.items() if v%2==0}

        diff = (max(odd_freq.values()) - min(even_freq.values()))

        return diff


