class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        # birth_yr={br:1 for br,dr in logs}
        death_yr=Counter(dr for br,dr in logs)
        logs.sort(key=lambda x:x[0])
        birth_yr={logs[0][0]:1}
        min_heap=[(-birth_yr[logs[0][0]],logs[0][0])]
        for i in range(1,len(logs)):
            br,dr=logs[i][0],logs[i][1]
            #birth_yr[br]=1
            prev_dr=logs[i-1][1]
            prev_br=logs[i-1][0]
            # if br<prev_dr :
            #     if br not in death_yr :
            #         birth_yr[br]=birth_yr[prev_br]+1
            #         # if br in birth_yr:
            #         #     birth_yr[br]+=1
            #     else:
            #         deaths=sum(death_yr[v] for v in death_yr if v<=br)
            #         for v in list(death_yr):
            #             if v<=br:
            #                 del death_yr[v]
            #         birth_yr[br]=1+birth_yr[prev_br]-deaths
            # else:
            #     deaths=sum(death_yr[v] for v in death_yr if v<=br)
            #     for v in list(death_yr):
            #             if v<=br:
            #                 del death_yr[v]
            #     birth_yr[br]=1+birth_yr[prev_br]-deaths
            # heapq.heappush(min_heap,(-birth_yr[br],br))
            new_deaths = sum(death_yr[y] for y in range(prev_br + 1, br + 1))
            
            # 3. Population at 'br' = previous population + 1 new birth - deaths since prev_br
            birth_yr[br] = birth_yr[prev_br] + 1 - new_deaths
            
            heapq.heappush(min_heap, (-birth_yr[br], br))
        return min_heap[0][-1]
                    

            


