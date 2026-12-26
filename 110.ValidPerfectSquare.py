class PerfectSquare:
    def __init__(self):
        self.number = int(input("Enter the Number: "))
        isSquare = self.isPerfectSquare(self.number)

        if(isSquare):
            print("Number is a Perfect Square")
        else:
            print("Number is not a Perfect Square")


    def isPerfectSquare(self, num: int) -> bool:
        if num < 0:
            return False
        d = 2
        while d * d <= num:
            count = 0
            while num % d == 0:
                count += 1
                num //= d
            if count % 2 != 0:
                return False
            d += 1
        return num == 1

def main():
    PerfectSquare()

main()