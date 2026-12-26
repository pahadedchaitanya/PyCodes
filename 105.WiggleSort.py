class WiggleSort:
    def __init__(self, array):
        self.nums = array
        self.wiggleSort(self.nums)

    def wiggleSort(self, nums: list[int]) -> None:
        nums.sort()
        mid = (len(nums)+1)//2
        right = nums[mid:][::-1]
        left = nums[:mid][::-1]

        for i,j in zip(range(1,len(nums),2),right):
            nums[i] = j

        for i,j in zip(range(0,len(nums),2),left):
            nums[i] = j

array = list(map(int, input("Enter array: ").split()))
sort = WiggleSort(array)
print(*sort.nums)

