def Elementscan(rows,column):
    M = []   
    for i in range(rows):
      row = []
      for j in range(column):
        ele = int(input())
        row.append(ele)
      M.append(row)
    return M

def MatrixPrint(M):
      
    for row in M:
      for k in row:
        print(k, end="  ")
      print()



def MatMultiply(M1,M2):
    R = [[0 for _ in range(len(M2[0]))] for _ in range(len(M1))]
    for i in range(len(M1)):             
        for j in range(len(M2[0])):       
            for k in range(len(M2)):
                R[i][j] += M1[i][k] * M2[k][j]
    return R


def main():
    r1,c1 = map(int, input("Enter the no. of rows and columns of 1st matrix: ").split())
    r2,c2 = map(int, input("Enter the no. of rows and columns of 2nd matrix: ").split())

    if(c1 != r2):
        print(" Matrix Multiplecation is not possible")

    else:
        print("Enter the element row-wise for 1st matrix: ")
        M1 = Elementscan(r1,c1)
        print("\n\n1st Matrix: ")
        MatrixPrint(M1)
        
        print("\nEnter the element row-wise for 2nd matrix: ")
        M2 = Elementscan(r2,c2)
        print("\n\n 2nd Matrix: ")
        MatrixPrint(M2)

        R = MatMultiply(M1,M2)
        print("\n\nProduct Matrix: ")
        MatrixPrint(R)
        

main()
