class TwoDimenstionMatrix(object):
    def searchMatrix(self, matrix, target):
         if not matrix or not matrix[0]:
             return False
         rows = len(matrix)
         cols = len(matrix[0])
         r = 0
         c = cols - 1
         while r < rows and c >= 0:
             if matrix[r][c] == target:
                 return True
             elif matrix[r][c] > target:
                 c -= 1
             else:
                 r += 1
         return False

matrix = [
    [1, 4, 7, 11, 15],
    [2, 5, 8, 12, 19],
    [3, 6, 9, 16, 22],
    [10, 13, 14, 17, 24],
    [18, 21, 23, 26, 30]
]
obj = TwoDimenstionMatrix()
print(obj.searchMatrix(matrix, 5))   # True
print(obj.searchMatrix(matrix, 20))  # False
