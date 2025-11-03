class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        R = len(matrix)
        C = len(matrix[0])
        col0_flag = 1
        
        for i in range(R):
            if matrix[i][0] == 0:
                col0_flag = 0
            
            for j in range(1, C):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        for i in range(R - 1, 0, -1):
            for j in range(C - 1, 0, -1):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        if matrix[0][0] == 0:
            for j in range(C):
                matrix[0][j] = 0
                
        if col0_flag == 0:
            for i in range(R):
                matrix[i][0] = 0