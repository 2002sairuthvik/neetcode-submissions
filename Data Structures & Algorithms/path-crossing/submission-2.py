class Solution:
    def isPathCrossing(self, path: str) -> bool:
        r, c = 0, 0
        visited = {(0, 0)}  # Set containing the tuple (0, 0)

        moves = {
            "N": (0, 1),
            "S": (0, -1),
            "E": (1, 0),
            "W": (-1, 0),
        }

        for step in path:
            dr, dc = moves[step]
            r, c = r + dr, c + dc
            if (r, c) in visited:
                return True
            visited.add((r, c))  # Record the newly visited coordinate!

        return False