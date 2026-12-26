class GreatestCommonDivisor:
    def __init__(self, arr: list):
        self.value = self.findGCD(arr)

    def findGCD(self, nums: list) -> int:
        nums.sort()
        s, l = nums[0], nums[-1]
        while s != 0:
            l, s = s, l % s

        return l

def main():
    array = list(map(int, input("Enter the Numbers: ").split()))
    gcd = GreatestCommonDivisor(array)
    print("Greatest Common Divisor: ", gcd.value)

main()