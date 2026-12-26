class Animal:
    def __init__(self, name):
        self.name = name
        print("Animal are living beings")


class Pet(Animal):
    def __init__(self, name):
        super().__init__(name)
        print("It's a pet")

    def sound(self):
        print("Pet makes Sound")

class Dog(Pet):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def sound(self):
        print("Dog barks")

    def display(self):
        print(self.name)
        print(self.breed)

class Aquatic():
    def __init__(self, name):
        self.name = name
        print("Aquatic lives in water")

class Fish(Aquatic, Pet):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def sound(self):
        print("Blob blob")

    def display(self):
        print(self.name)
        print(self.breed)

class Inheritence:
    def main(self):
        d = Dog("Tommy", "Labrador")
        d.display()
        d.sound()
        print()
        f = Fish("Goldfish","Tiny")
        f.display()
        f.sound()

if __name__ == "__main__":
    args = Inheritence().main()