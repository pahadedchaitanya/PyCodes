import numpy as np

mylist = np.random.choice(100, 20, replace=False)
print(mylist)
def searchElement(target):
    f = False
    for i in range(len(mylist)):
        if mylist[i] == target:
            print(f"{target} found at index {i}")
            f = True
            break
    if not f:
        print(f"{target} not found")

while True: searchElement(int(input("Enter a number: ")))