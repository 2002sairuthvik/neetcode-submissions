class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        starts,ends=zip(*paths)
        return (set(ends)-set(starts)).pop()
