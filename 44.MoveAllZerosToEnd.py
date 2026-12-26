class MAZTE(object):
    def __init__(self, numbers):
        if len(numbers) < 15:
            self.numbers = self.pushZerosToEnd(numbers)
        else:
            self.numbers = self.pushZeroToEnd(numbers)

    def pushZerosToEnd(self, arr):
        nonzeros = []
        zeros = []

        for n in arr:
            if n == 0:
                zeros.append(0)
            else:
                nonzeros.append(n)

        return nonzeros + zeros

    def pushZeroToEnd(self, numbers):
        nonzeros = []

        for num in numbers:
            if num != 0:
                nonzeros.append(num)

        return nonzeros + [0] * (len(numbers) - len(nonzeros))


def main():
    arraylist = list(map(int, input("Enter the numbers: ").split()))
    obj = MAZTE(arraylist)
    print(obj.numbers)


if __name__ == "__main__":
    main()