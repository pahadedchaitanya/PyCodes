def main():
    num = int(input("Enter a Number: "))
    sum = 0
    t = num
    order = len(str(num))

    while t > 0:
        d = t % 10
        sum += d**order
        t //= 10

    if num == sum:
        print("It is an Armstrong Number")
    else:
        print("It is an Armstrong Number")

main()
