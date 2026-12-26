class NumberReplacement:
    def __init__(self, num):
        self.values = [num]
        self.ops = self.integerReplacement(num)

    def integerReplacement(self, n: int) -> int:
        count = 0

        while n != 1:
            if n % 2 == 0:
                n //= 2
            elif n == 3 or n % 4 == 1:
                n -= 1
            else:
                n += 1

            count += 1
            self.values.append(n)

        return count


def main():
    xchange = NumberReplacement(int(input("Enter the number: ")))
    print("Minimum No. of Operations needed =", xchange.ops)
    print("Intermediate Values =", *xchange.values)

main()