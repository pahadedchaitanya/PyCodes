def main():
    totalballs = int(input("Enter total no of balls: "))
    i = totalballs
    exballs = 0

    while i % 6 != 0:
        exballs = exballs + 1
        i = i - 1

    whovers = i // 6
    exballs = exballs / 10
    totalovrs = whovers + exballs

    print("Overs: " + str(totalovrs))

while True:
    main()
