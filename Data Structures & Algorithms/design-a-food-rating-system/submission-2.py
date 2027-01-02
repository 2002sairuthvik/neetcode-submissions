class FoodRatings:
    def __init__(self, foods: List[str], cuisines: List[str], ratings: List[int]):
        self.cuisine_foods=defaultdict(list) # cuisine -> (rating,food)
        self.food_rating={}
        self.food_to_cuisine={}
        for i in range(len(cuisines)):
            heapq.heappush(self.cuisine_foods[cuisines[i]],(-ratings[i],foods[i]))
            self.food_rating[foods[i]]=ratings[i]
            self.food_to_cuisine[foods[i]]=cuisines[i]
    def changeRating(self, food: str, newRating: int) -> None:
        self.food_rating[food]=newRating
        cuisine=self.food_to_cuisine[food]
        heapq.heappush(self.cuisine_foods[cuisine],(-newRating,food))
        
    def highestRated(self, cuisine: str) -> str:
        heap=self.cuisine_foods[cuisine]
        while heap and -heap[0][0]!=self.food_rating[heap[0][1]]:
            heapq.heappop(heap)
        return heap[0][1]

        
