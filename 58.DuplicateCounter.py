def DuplicateCounter(array):
    array.sort()
    count = {}
    for num in array:
        if num in count:
            count[num] += 1
        else:
            count[num] = 1
    for key, value in count.items():
        print(key, value)

DuplicateCounter(list(map(int, input("Enter the Numbers: ").rstrip().split())))