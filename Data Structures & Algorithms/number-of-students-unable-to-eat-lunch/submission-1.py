class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        counter=Counter(students)
        for item in sandwiches:
            if counter[item]==0:
                break
            else:
                counter[item]-=1
        return sum(counter.values())