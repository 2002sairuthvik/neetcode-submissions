class Solution:
    def destCity(self, paths: List[List[str]]) -> str:

        route={}
        for cities in paths:
            city,dest=cities[0],cities[1]
            route[city]=dest
        
        for cities in route:
            destination=route[cities]
            if destination not in route:
                return destination
            else:
                destination =route[destination]