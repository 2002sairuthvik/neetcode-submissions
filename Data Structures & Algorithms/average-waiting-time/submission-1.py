class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        chef_time=0
        waiting_time=0
        for arrival,prep in customers:
            if chef_time==0:
                chef_time=arrival+prep
            elif chef_time>0 and chef_time>arrival:
                chef_time+=prep
            elif chef_time>0 and arrival>=chef_time:
                chef_time=arrival+prep
            waiting_time+=chef_time-arrival
        
        return waiting_time/len(customers)