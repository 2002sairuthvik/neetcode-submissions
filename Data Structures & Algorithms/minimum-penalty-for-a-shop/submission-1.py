class Solution:
    def bestClosingTime(self, customers: str) -> int:
        cur_penalty=0
        min_penalty=0
        best_hour=0

        for i in range(len(customers)):
            if customers[i]=='Y':
                cur_penalty-=1
            else:
                cur_penalty+=1
            
            if cur_penalty<min_penalty:
                best_hour=i+1
                min_penalty=cur_penalty
        return best_hour