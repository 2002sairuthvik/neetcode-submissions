class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        q=deque(students)
        stack=sandwiches[::-1]
        rotations=0

        while q and rotations<len(q):
            if q[0]==stack[-1]:
                stack.pop()
                q.popleft()
                rotations=0
            else:
                q.append(q.popleft())
                rotations+=1
        
        return len(q)