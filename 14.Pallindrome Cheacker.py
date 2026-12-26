class Pallindrome:
    def __init__(self, inp):
        self.inp = inp
        self.torf = self.IsPalli(self.inp)

    def IsPalli(self, s):
        return s == s[::-1]

    def __str__(self):
        return "Yes, it's a Pallindrome!" if self.torf else "No, it's not a Pallindrome."


def main():
    inp = input("Enter the Number or Word:(Caution: It's case sensetive) ")
    p = Pallindrome(inp)
    print(p)
main()
