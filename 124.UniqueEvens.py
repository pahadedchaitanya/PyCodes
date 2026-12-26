import sys
from itertools import permutations
from numpy import sort


class UniqueEvens:
    def ThreeDigitEvenNumbers(self, digits: list[int]) -> list[int]:
        numbers = set()
        for p in permutations(digits, 3):
            if p[0] != 0 and p[2] % 2 == 0:
                numbers.add(p[0] * 100 + p[1] * 10 + p[2])

        return sort(list(numbers))

def main():
    digits = list(map(int, input("Enter the Digits: ").rstrip().split()))
    obj = UniqueEvens()
    nums = obj.ThreeDigitEvenNumbers(digits)
    if len(nums) == 0:
        print("No even numbers possible for passes digits.")
        sys.exit(1)
    print('Three digit Numbers: \n')
    print(*nums)

main()


























# from math import factorial
# from collections import Counter
# def EvenNumbers(digits: list[int]) -> int:
#     count = Counter(digits)
#     n = len(digits)
#     ans = 0
#
#     for even in [0, 2, 4, 6, 8]:
#         if count[even] == 0:
#             continue
#
#         count[even] -= 1
#
#         denominator = 1
#         for x in count.values():
#             denominator *= factorial(x)
#
#         total = factorial(n - 1) // denominator
#
#         if count[0] > 0:
#             denominator = 1
#             for x in count.values():
#                 denominator *= factorial(x)
#
#             invalid = factorial(n - 2) // (denominator // count[0])
#             total -= invalid
#
#         ans += total
#         count[even] += 1
#
#     return ans