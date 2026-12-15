class Solution:
    def isPathCrossing(self, path: str) -> bool:
        r,c=(0,0)
        directions=[(0,1),(0,-1),(1,0),(-1,0)]
        visited=set([(r,c)])
        for i in range(len(path)):
            if path[i]=="N":
                r,c = r+directions[0][0],c+directions[0][-1]
            if path[i]=="S":
                r,c = r+directions[1][0],c+directions[1][-1]
            if path[i]=="E":
                r,c = r+directions[2][0],c+directions[2][-1]
            if path[i]=="W":
                r,c = r+directions[3][0],c+directions[3][-1]
            if (r,c) in visited:
                return True
            visited.add((r,c))
            
        return False