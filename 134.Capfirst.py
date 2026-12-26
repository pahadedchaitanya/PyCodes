class Sentence(str):
    def capfirst(self):
        words = self.split()

        if not words:
            return []

        return [
            word[0].upper() + word[1:]
            for word in words
        ]


def input(prompt=""):
    return Sentence(__builtins__.input(prompt))


a = input("Enter a sentence: ")
a = a.capfirst()
print(*a)
