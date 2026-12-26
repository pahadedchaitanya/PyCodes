def miniMaxSum(arr):
    arr.sort()
    restsum = 0
    for i in range(1,len(arr)-1):
        restsum += arr[i]
    minsum = restsum + arr[0]
    maxsum = restsum + arr[len(arr)-1]
    print(minsum, maxsum)

if __name__ == '__main__':
    arr = list(map(int, input("Enter the Numbers: ").rstrip().split()))
    miniMaxSum(arr)
