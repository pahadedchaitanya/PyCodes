import numpy as np

class MaximumGap:
    def __init__(self):
        self.array = list(map(int, input("Enter the Numbers: ").rstrip().split()))
        self.max_gap = self.maximumGap(self.array)

    def maximumGap(self, nums: list[int]) -> int:
        if len(nums) < 2:
            return 0

        arr = np.asarray(nums)
        arr.sort()

        gaps = arr[1:] - arr[:-1]

        return int(np.max(gaps))
    
    def __str__(self):
        return f"Maximum gap: {self.max_gap}"

def main():
    gap = MaximumGap()
    print(gap)

main()