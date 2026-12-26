class SmallCount_one(object):
    def countSmaller(self, nums):
        result = []
        for i in range(len(nums)):
            count = 0
            for j in range(i+1, len(nums)):
                if nums[i] > nums[j]:
                    count += 1
            result.append(count)
        return result

class SmallCount_two(object):
    def countSmaller(self, nums):
        n = len(nums)
        result = [0] * n
        enum = [(nums[i], i) for i in range(n)]
        def merge_sort(arr):
            mid = len(arr) // 2
            if mid:
                left = merge_sort(arr[:mid])
                right = merge_sort(arr[mid:])
                merged = []
                i = j = 0
                while i < len(left) or j < len(right):
                    if j == len(right) or (i < len(left) and left[i][0] <= right[j][0]):
                        result[left[i][1]] += j
                        merged.append(left[i])
                        i += 1
                    else:
                        merged.append(right[j])
                        j += 1
                return merged
            return arr
        merge_sort(enum)
        return result

class Solution(object):
    def countSmaller(self, nums):
        def sort(enum):
            half = len(enum) / 2
            if half:
                left, right = sort(enum[:half]), sort(enum[half:])
                m, n = len(left), len(right)
                i = j = 0
                while i < m or j < n:
                    if j == n or i < m and left[i][1] <= right[j][1]:
                        enum[i+j] = left[i]
                        smaller[left[i][0]] += j
                        i += 1
                    else:
                        enum[i+j] = right[j]
                        j += 1
            return enum
        smaller = [0] * len(nums)
        sort(list(enumerate(nums)))
        return smaller

def main():
    nums = list(map(int, input().split()))
    s = SmallCount_one()
    print(s.countSmaller(nums))

main()