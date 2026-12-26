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
        print(k, end=" ")
      print()



def MatAdd(M1,M2):
    R = []
    for i in range(len(M1)):
        row = []
        for j in range(len(M1[0])):
            row.append(M1[i][j] + M2[i][j])
        R.append(row)
    return R


def main():
    r1,c1 = map(int, input("Enter the no. of rows and columns of 1st matrix: ").split())
    r2,c2 = map(int, input("Enter the no. of rows and columns of 2nd matrix: ").split())

    if(r1 == r2 and c1 == c2):
        print("Enter the element row-wise for 1st matrix: ")
        M1 = Elementscan(r1,c1)
        print("\n\n1st Matrix: ")
        MatrixPrint(M1)
        
        print("\nEnter the element row-wise for 2nd matrix: ")
        M2 = Elementscan(r2,c2)
        print("\n\n2nd Matrix: ")
        MatrixPrint(M2)
    
        R = MatAdd(M1,M2)
        print("\n\nSumation Matrix: ")
        MatrixPrint(R)
    else:
        print(" Matrix Addition is not possible :(")    

main()
