class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        queue = deque(senate)
        r_count = senate.count("R")
        d_count = len(senate) - r_count
        r_bans = 0  # Pending bans owed against Radiant
        d_bans = 0  # Pending bans owed against Dire

        while r_count > 0 and d_count > 0:
            curr = queue.popleft()
            if curr == "R":
                if r_bans > 0:
                    r_bans -= 1
                    r_count -= 1
                else:
                    d_bans += 1
                    queue.append("R")
            else:
                if d_bans > 0:
                    d_bans -= 1
                    d_count -= 1
                else:
                    r_bans += 1
                    queue.append("D")

        return "Radiant" if r_count > 0 else "Dire"