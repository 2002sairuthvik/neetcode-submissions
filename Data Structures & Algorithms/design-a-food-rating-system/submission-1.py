from sortedcontainers import SortedSet
class FoodRatings:
    def __init__(self, foods: List[str], cuisines: List[str], ratings: List[int]):
        self.cuisinefoods=defaultdict(SortedSet) #cuisine -> (rating,food)
        self.cuisines={} #food->cuisine
        self.ratings={} #food->rating
        for i in range(len(foods)):
            self.cuisinefoods[cuisines[i]].add((-ratings[i],foods[i]))
            self.cuisines[foods[i]]=cuisines[i]
            self.ratings[foods[i]]=ratings[i]
        
    def changeRating(self, food: str, newRating: int) -> None:
        c=self.cuisines[food]
        r=self.ratings[food]
        self.cuisinefoods[c].remove((-r,food))
        self.cuisinefoods[c].add((-newRating,food))
        self.ratings[food]=newRating
        
    def highestRated(self, cuisine: str) -> str:
        
        return self.cuisinefoods[cuisine][0][1]
        
