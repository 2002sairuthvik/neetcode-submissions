class Solution:
    def isPathCrossing(self, path: str) -> bool:
        visited=set()
        for i in range(len(path)):
            if path[i] in visited:
                return True
            visited.add(path[i])
        return False