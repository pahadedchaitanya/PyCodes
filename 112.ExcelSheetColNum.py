class Excel:
    def titleToNumber(self, columnTitle: str) -> int:
        columnTitle = columnTitle.upper()
        n = 0

        for char in columnTitle:
            n = n * 26 + self.value(char)

        return n

    @staticmethod
    def value(char: str) -> int:
        return ord(char) - ord('A') + 1


string = 'zy'
ex = Excel()
headval = ex.titleToNumber(string)
print(headval)