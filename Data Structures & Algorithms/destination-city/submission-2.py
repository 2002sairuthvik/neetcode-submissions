class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        
        starting_cities={src for src,_ in paths}

        for _,dest in paths:
            if dest not in starting_cities:
                return dest
