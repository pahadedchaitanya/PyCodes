class SummaryRanges:
    def __init__(self, nums):
        self.ranges = self.summaryRanges(nums)

    def summaryRanges(self, nums: list) -> list:

        if not nums:
            return []
        rangeList = []
        start = 0

        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1] + 1:
                if start == i - 1:
                    rangeList.append(str(nums[start]))
                else:
                    rangeList.append(str(nums[start]) + "->" + str(nums[i - 1]))

                start = i

        if start == len(nums) - 1:
            rangeList.append(str(nums[start]))
        else:
            rangeList.append(str(nums[start]) + "->" + str(nums[-1]))

        return rangeList


def main():
    arr = list(map(int, input("Enter the Numbers: ").split()))
    arr.sort()

    obj = SummaryRanges(arr)
    print(*obj.ranges)


main()