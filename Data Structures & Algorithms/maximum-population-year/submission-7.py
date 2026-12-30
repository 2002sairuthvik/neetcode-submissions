class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        OFFSET=1950
        diff=[0]*101
        for birth,death in logs:
            diff[birth-OFFSET]+=1
            diff[death-OFFSET]-=1
        
        max_pop=0
        cur_pop=0
        best_yr=OFFSET
        for i,delta in enumerate(diff):
            cur_pop+=delta
            if cur_pop>max_pop:
                max_pop=cur_pop
                best_yr=OFFSET+i
        return best_yr
