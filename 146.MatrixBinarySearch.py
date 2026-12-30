
class MatrixBinarySearch:
    def __init__(self, matrix: list, target: int) -> None:
        self.cords = self.search(matrix, target)

    def __str__(self):
        if self.cords:
            return f"Target is present at {self.cords}"
        else:
            return "Target is not present"

    def search(self, matrix: list[list[int]], target: int) -> tuple:
        m = len(matrix)
        n = len(matrix[0])

        left = 0
        right = m - 1

        while left <= right:
            mid = (left + right) // 2

            if matrix[mid][-1] == target:
                return (mid, n - 1)
            elif matrix[mid][-1] < target:
                left = mid + 1
            else:
                right = mid - 1

        row = left

        if row >= m:
            return ()

        left = 0
        right = n - 1

        while left <= right:
            mid = (left + right) // 2

            if matrix[row][mid] == target:
                return (row, mid)
            elif matrix[row][mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return ()


def main():
    matrix = inputMatrix()
    target = int(input("Enter target: "))
    s = MatrixBinarySearch(matrix, target)
    print(s)

def inputMatrix():
    m = int(input("Enter number of rows: "))
    n = int(input("Enter number of columns: "))
    matrix = []

    for i in range(m):
        row = list(map(int, input(f"Enter row {i + 1}: ").split()))

        if len(row) != n:
            print(f"Please enter exactly {n} elements.")
            return inputMatrix()
        matrix.append(row)
    return matrix

main()