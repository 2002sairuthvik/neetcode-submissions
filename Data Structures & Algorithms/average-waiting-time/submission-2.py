class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        chef_time=customers[0][0]+customers[0][1]
        waiting_time=chef_time-customers[0][0]
        for i in range(1,len(customers)):
            arrival,prep=customers[i][0],customers[i][1]
            if chef_time>arrival:
                chef_time+=prep
            elif arrival>=chef_time:
                chef_time=arrival+prep
            waiting_time+=chef_time-arrival
        
        return waiting_time/len(customers)