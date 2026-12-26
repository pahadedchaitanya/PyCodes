# class Matrix:
#   def __init__(self, r, c):
#     self.r = r
#     self.c = c
#     self.Mat = self.ElementScanPrint(self.r, self.c)
#     self.TransposeMatrix(self.Mat, self.r, self.c)
#
#   def TransposeMatrix(self, Matrix, i, j):
#     tr = j
#     tc = i
#     T = []
#     for a in range(tr):
#       transrow = []
#       for b in range(tc):
#         transrow.append(Matrix[b][a])
#       T.append(transrow)
#
#     print("\n")
#     print("Transposed Matrix: ")
#     for transrow in T:
#       for e in transrow:
#         print(e, end="  ")
#       print()
#
#   def ElementScanPrint(self, r, c):
#     M = []
#     print("Enter the element row-wise: ")
#     for i in range(r):
#       row = []
#       for j in range(c):
#         ele = int(input())
#         row.append(ele)
#       M.append(row)
#
#     print("\n")
#     print("Real Matrix: ")
#     for row in M:
#       for k in row:
#         print(k, end="  ")
#       print()
#
#     return M
#
# def main():
#   row = int(input("Enter the no. of rows: "))
#   column = int(input("Enter the no. of columns: "))
#   m = Matrix(row, column)
#
# main()


class Matrix:
    def transpose(self, matrix: list) -> list:
      T = [ 0 for i in range(len(matrix)) for j in range(len(matrix))]
      print(T)
      for i in matrix:
        pass
mat = Matrix()
mat.transpose([[1, 2, 3], [4, 5, 6], [7, 8, 9]])



