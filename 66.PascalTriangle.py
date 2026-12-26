class PascalTriangle(object):
    def pascaltriangle(self, numRows):
        triangle = []
        for i in range(numRows):
            row = [1]
            if triangle:
                prev = triangle[-1]
                for j in range(len(prev) - 1):
                    row.append(prev[j] + prev[j+1])
                row.append(1)
            triangle.append(row)
        return triangle

# Create object
obj = PascalTriangle()
a = obj.pascaltriangle(4)
print(*a)