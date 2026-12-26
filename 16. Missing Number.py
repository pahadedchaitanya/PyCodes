def missingNumber(arr):
    n = len(arr) + 1
    total = n * (n + 1) // 2
    return total - sum(arr)


arr = list(map(int, input().split()))
num = missingNumber(arr)
print(num)
