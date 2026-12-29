class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int):
        self.spaces={1:big,2:medium,3:small}
        pass


    def addCar(self, carType: int) -> bool:
        if carType in self.spaces and self.spaces[carType]>=1:
            self.spaces[carType]-=1
            return True
        else:
            return False
        
