class UndergroundSystem:
    def __init__(self):
        self.checkInMap={} #id->(startStation,t)
        self.route={} # (startStation,endStation)->[totaltime,count]
    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.checkInMap[id]=(stationName,t)
        
    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start,time=self.checkInMap[id]
        if (start,stationName) not in self.route:
            self.route[(start,stationName)]=[0,0]
        self.route[(start,stationName)][0]+=t-time
        self.route[(start,stationName)][1]+=1

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total,count=self.route[(startStation,endStation)]
        return total/count
