class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        senate=list(senate)
        D,R = deque(),deque()

        for i,c in enumerate(senate):
            if c=="R":
                R.append(i)
            else:
                D.append(i)
        
        while D and R :
            dTurn=D.popleft()
            Rturn=R.popleft()
            if Rturn<dTurn:
                R.append(Rturn+len(senate))
            else:
                D.append(dTurn+len(senate))
        


        return "Radiant" if R else "Dire"