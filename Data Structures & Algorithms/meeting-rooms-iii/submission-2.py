class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        meetings.sort()
        room_end = [0] * n
        count = [0] * n

        for start, end in meetings:
            chosen_room = -1
            earliest_end = float("inf")
            earliest_room = 0

            for r in range(n):
                # Track earliest-ending room in case all rooms are busy
                if room_end[r] < earliest_end:
                    earliest_end = room_end[r]
                    earliest_room = r
                # First room (lowest index) already free at or before 'start'
                if room_end[r] <= start:
                    chosen_room = r
                    break

            if chosen_room != -1:
                room_end[chosen_room] = end
                count[chosen_room] += 1
            else:
                room_end[earliest_room] += end - start
                count[earliest_room] += 1

        return count.index(max(count))