class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.mat = matrix
        self.prefixsum = [[0] * len(matrix[0]) for _ in range(len(matrix))]

        for row in range(len(matrix)):
            self.prefixsum[row][0] = matrix[row][0]
            for col in range(1,len(matrix[0])):
                self.prefixsum[row][col] = self.prefixsum[row][col-1] + matrix[row][col]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total = 0
        for row in range(row1,row2+1):
            if col1 > 0:
                total += self.prefixsum[row][col2] - self.prefixsum[row][col1-1]
            else:
                total += self.prefixsum[row][col2]
        return total
        # total = 0
        # for i in range(row1,row2+1):
        #     for j in range(col1,col2+1):
        #         total += self.mat[i][j]
        # return total
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)