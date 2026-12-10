class Solution(object):
    def setZeroes(self, matrix):
        rows = len(matrix)
        cols = len(matrix[0])
        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == 0:
                    for k in range(cols):
                        if matrix[i][k] != 0:
                            matrix[i][k] = -10
                    matrix[i][j] = 0
                    for k in range(rows):
                        if matrix[k][j] != 0:
                            matrix[k][j] = -10
                    matrix[i][j] = 0
        
        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == -10:
                    matrix[i][j] = 0