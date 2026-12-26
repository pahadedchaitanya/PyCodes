def SimpleArraySum(ar):
    sum = 0
    for i in range(len(ar)):
        sum += ar[i]
    return sum

def main():
    print(SimpleArraySum(list(map(int,
                    input("Enter the array elements space sepreated: "
                          ).split()))))

if __name__ == "__main__":
    main()