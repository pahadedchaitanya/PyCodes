def SecondLargest(arr):
    arr.sort()
    arr = set(arr)
    arr = list(arr)
    print(arr)
    return arr[len(arr)-2]
print(SecondLargest(list(map(int, input("Enter the Numbers: ").rstrip().split()))))