class LTCDBank:
    def __init__(self, day):
        self.saved_money = self.totalMoney(day)

    def __str__(self):
        return f"Total Saved Money: ${self.saved_money}"

    def totalMoney(self, n: int) -> int:
        totalsaved = 0
        lastmonday = 1
        deposit = 1
        
        for day in range(n):
            if day % 7 == 0:
                deposit = lastmonday
                lastmonday += 1
            else:
                deposit += 1

            totalsaved += deposit

        return totalsaved

def main():
    days = int(input("Enter the total no. of days: "))
    savesacc = LTCDBank(days)
    print(savesacc)

main()
                
                
            
            
