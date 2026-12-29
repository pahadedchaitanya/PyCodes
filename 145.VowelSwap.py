class VowelSwap:
    def __init__(object):
        s = list(input("Enter the String: "))
        object.s = object.vowelSwap(s)

    def __str__(object):
        return f"Vowel Swap Result: {object.s}"

    def vowelSwap(object, s: list) -> str:
        left = 0
        right = len(s) - 1

        while left < right:
            if s[left].lower() in 'aeiou':
                if s[right].lower() in 'aeiou':
                    s[left], s[right] = s[right], s[left]
                    left += 1
                    right -= 1
                else:
                    right -= 1
            else:
                left += 1

        return ''.join(s)


def main():
    print(VowelSwap())


main()
