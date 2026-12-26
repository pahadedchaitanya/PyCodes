class PartialStringReverse:
    def __new__(self, string, partition):
        return self.reverseStr(string, partition)

    @staticmethod
    def reverseStr(s: str, k: int) -> str:
        result = ""
        for i in range(0, len(s), 2 * k):
            first = s[i:i+k]
            second = s[i+k:i+2*k]
            first = first[::-1]
            result += first + second
        return result


def main():
    string = input("Enter the String: ")
    k = int(input("Enter the partition-size: "))
    psr = PartialStringReverse(string, k)
    print(psr)


main()