class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        meetings.sort()

        available=[i for i in range(n)] #room_num
        used=[] #(end_time,room_num)
        count=[0]*n

        for start,end in meetings:
            #Finish meetings
            while used and start>=used[0][0]:
                _,room = heapq.heapop(used)
                heapq.heappush(available,room)

            # no room is available
            if not available:
                end_time,room = heapq.heappop(used)
                end=end_time + end-start
                heapq.heappush(available,room)

            #room is available
            room = heapq.heappop(available)
            heapq.heappush(used,(end,room))
            count[room]+=1
            

        return count.index(max(count))

