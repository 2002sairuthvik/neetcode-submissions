class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:

        rows,cols = len(matrix),len(matrix[0])

        for r in range(rows): 
            for c in range(rows+1,rows):
                matrix[r][c],matrix[c][r]=matrix[c][r],matrix[r][c]
        
        return matrix