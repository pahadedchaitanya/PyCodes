class LeastSummationIndex:
    def smallestIndex(self, nums: list[int]) -> int:
        for index, i in enumerate(nums):
            if self.digitsum(i) == index:
                return index
        return -1

    def digitsum(self, n: int) -> int:
        total = 0

        while n > 0:
            total += n % 10
            n //= 10

        return total


obj = LeastSummationIndex()
arr = list(map(int, input("Enter the Numbers: ").rstrip().split()))
print(obj.smallestIndex(arr))
