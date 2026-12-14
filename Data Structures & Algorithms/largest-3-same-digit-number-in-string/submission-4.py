class Solution:
    def largestGoodInteger(self, num: str) -> str:
        for digit in "9876543210":
            target=digit*3
            if target in num:
                return target
        return ""