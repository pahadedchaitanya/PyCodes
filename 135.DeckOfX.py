class DeckOfX:
    def __init__(self, arr: list):
        if self.hasGroupsSizeX(arr):
            print("Partition is possible for the Deck")
        else:
            print("Partition is impossible for the Deck")

    def hasGroupsSizeX(self, deck: list[int]) -> bool:
        count = {}
        for num in deck:
            count[num] = count.get(num, 0) + 1

        return self.findGCD(list(count.values())) > 1

    def findGCD(self, nums: list[int]) -> int:
        result = nums[0]

        for num in nums[1:]:
            while num != 0:
                result, num = num, result % num

            if result == 1:
                return 1

        return result

def main():
    cards = list(map(int, input("Enter the Cards digits: ").rstrip().split()))
    DeckOfX(cards)

main()