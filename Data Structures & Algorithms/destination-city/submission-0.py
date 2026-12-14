class Solution:
    def destCity(self, paths: List[List[str]]) -> str:

        route={}
        for cities in paths:
            city,dest=cities[0],cities[1]
            route[city]=dest
        
        for cities in route:
            destination=route[cities]
            if destination in route:
                destination=route[destination]
            else:
                return destination