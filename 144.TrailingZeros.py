def TrailingZeros(n: int) -> int:
    p = 1
    zeros = 0

    while 5**p <= n:
        zeros += n // (5**p)
        p += 1

    return zeros

zeros = TrailingZeros(int(input("Enter the Number: ")))
print(zeros)
