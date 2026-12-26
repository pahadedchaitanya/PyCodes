class HouseRobber:
    def __init__(self, houses):
        self.stolenmoney = self.robbery(houses)
    @staticmethod
    def robbery(nums):
        prevmaxmoney = 0
        maxmoney = 0

        for money in nums:
            presentmaxmoney = max(maxmoney, prevmaxmoney + money)
            prevmaxmoney, maxmoney = maxmoney, presentmaxmoney

        return maxmoney

def main():
    houses = list(map(int, input("Enter the Money present in the houses: ").split()))
    thief = HouseRobber(houses)
    print(thief.stolenmoney)

main()