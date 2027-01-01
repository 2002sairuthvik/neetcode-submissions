class UndergroundSystem:
    def __init__(self):
        self.CI_map=defaultdict(list)
        self.CO_map=defaultdict(list)
    def checkIn(self, id: int, stationName: str, t: int) -> None:
        if stationName in self.CI_map:
            self.CI_map[stationName].append(t)
        self.CI_map[stationName].append(t)
    def checkOut(self, id: int, stationName: str, t: int) -> None:
        if stationName in self.CO_map:
            self.CO_map[stationName].append(t)
        self.CO_map[stationName].append(t)
        
    def getAverageTime(self, startStation: str, endStation: str) -> float:
        esum,l=sum(self.CO_map[endStation]),len(self.CO_map[endStation])
        ssum=sum(self.CI_map[startStation][0:l])
        return (esum-ssum)/l
        
