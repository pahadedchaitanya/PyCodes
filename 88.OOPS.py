class Information:

    def __init__(self, name=None, surname=None, age=None, gender=None, blood=None):

        self.name = name
        self.surname = surname
        self.age = age
        self.gender = gender
        self.blood = blood

    def __del__(self):

        self.work()

        print("Destroyed")

    def work(self):

        if self.name is not None:
            print(self.name)

        if self.surname is not None:
            print(self.surname)

        if self.age is not None:
            print(self.age)

        if self.gender is not None:
            print(self.gender)

        if self.blood is not None:
            print(self.blood)


def main():
    b = Information("b is")
    a = Information("a is")
    obj1 = Information(name="Chaitanya", surname="Pahade")
    obj1 = 95
    obj2 = Information(age=20, gender="Male")
    obj2 = 95
    obj3 = Information(blood="AB+")
    obj3 = 95
    print("Main ENDS")
main()