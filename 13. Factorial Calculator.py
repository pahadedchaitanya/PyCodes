class Factorial:
    def __init__(self,n):

        self.n = n
        self.f = 1
        
        if (n == 0 or n == 1):
            self.f = 1
            
        else:
            x = n
            while (x != 0):
                self.f *= x
                x -= 1
                
    def __str__(self):
        return str(self.f)

def main():
    n = int(input("Enter the Number: "))
    print()
    f = Factorial(n)
    print(f"Factorial of {n} is {f}.")

main()                           
            
            
    
