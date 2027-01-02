class FoodRatings:
    def __init__(self, foods: List[str], cuisines: List[str], ratings: List[int]):
        self.cuisine_foods=defaultdict(list)
        self.food_rating=defaultdict(int)
        for i in range(len(cuisines)):
            self.cuisine_foods[cuisines[i]].append(foods[i])
            self.food_rating[foods[i]]=ratings[i]
    def changeRating(self, food: str, newRating: int) -> None:
        if food in self.food_rating:
            self.food_rating[food]=newRating
        
    def highestRated(self, cuisine: str) -> str:
        self.heap=[]
        for food in self.cuisine_foods[cuisine]:
            fr=-1*self.food_rating[food]
            heapq.heappush(self.heap,(fr,food))
        return self.heap[0][1]

        
