class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        row = [1] * (rowIndex + 1)

        for i in range(1, rowIndex + 1):
            # Traverse backwards so row[j - 1] is still the value from the previous row
            for j in range(i - 1, 0, -1):
                row[j] += row[j - 1]

        return row 