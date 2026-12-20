class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        user_visits=defaultdict(list)
        for _,user,site in sorted(zip(timestamp,username,website)):
            user_visits[user].append(site)
        
        pattern_counts=Counter()
        for sites in user_visits.values():
            if len(sites)>=3:
                unique_patterns=set(combinations(sites,3))
                for pattern in unique_patterns:
                    pattern_counts[pattern]+=1
        
        heap=[(-count,pattern) for pattern,count in pattern_counts.items()]   
        heapq.heapify(heap)
        return list(heap[0][1])
