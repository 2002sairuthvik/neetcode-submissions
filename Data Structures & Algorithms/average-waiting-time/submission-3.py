class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        chef_time=0
        waiting_time=0
        for arrival,prep in customers:
            chef_time=max(chef_time,arrival)+prep
            waiting_time+=chef_time-arrival
        return waiting_time/len(customers)