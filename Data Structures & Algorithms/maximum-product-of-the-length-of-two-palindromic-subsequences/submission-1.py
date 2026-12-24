class Solution:
    def maxProduct(self, s: str) -> int:
        n = len(s)
        res = 0
        s1 = []
        s2 = []

        def is_pali(arr: list[str]) -> bool:
            return arr == arr[::-1]

        def dfs(i: int):
            nonlocal res
            if i == n:
                if is_pali(s1) and is_pali(s2):
                    res = max(res, len(s1) * len(s2))
                return

            # Choice 1: Skip s[i]
            dfs(i + 1)

            # Choice 2: Add s[i] to s1
            s1.append(s[i])
            dfs(i + 1)
            s1.pop()

            # Choice 3: Add s[i] to s2
            s2.append(s[i])
            dfs(i + 1)
            s2.pop()

        dfs(0)
        return res