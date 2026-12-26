import copy as cpy

class Zero:
    def setZeroes(self, matrix):
        zero_org = []
        m = cpy.deepcopy(matrix)
        
        for l in range(len(matrix)):
            for i, x in enumerate(matrix[l]):
                if x == 0:
                    zero_org.append(i)
                    m[l] = [0]*len(m[l])
                    
        for j in zero_org:
            for k in m:
                k[j] = 0
                    
        matrix[:] = m
        
mat = [[1,1,1],[1,0,1],[1,1,1]]
z = Zero()
z.setZeroes(mat)

for i in mat:
    print(i)

                
            
            
    
