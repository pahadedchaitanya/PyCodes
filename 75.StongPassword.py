class StrongPassword:
    def __init__(self, pwd):
        self.strength = self.strongPasswordChecker(pwd)

    def strongPasswordChecker(self, password):
        n = len(password)

        l = u = d = 1
        for c in password:
            if c.islower():
                l = 0
            elif c.isupper():
                u = 0
            elif c.isdigit():
                d = 0

        miss = l + u + d

        arr = []
        i = 0

        while i < n:
            j = i

            while i < n and password[i] == password[j]:
                i += 1

            arr.append(i - j)

        if n < 6:
            return max(miss, 6 - n)

        rep = sum(x // 3 for x in arr)

        if n <= 20:
            return max(miss, rep)

        delete = n - 20

        for k in range(len(arr)):
            if delete > 0 and arr[k] >= 3 and arr[k] % 3 == 0:
                arr[k] -= 1
                delete -= 1

        for k in range(len(arr)):
            if delete > 0 and arr[k] >= 3 and arr[k] % 3 == 1:
                t = min(delete, 2)
                arr[k] -= t
                delete -= t

        for k in range(len(arr)):
            if delete > 0 and arr[k] >= 3:
                t = min(delete, arr[k] - 2)
                arr[k] -= t
                delete -= t

        rep = sum(x // 3 for x in arr)

        return (n - 20) + max(miss, rep)


password = input("Enter the password: ")

obj = StrongPassword(password)

print("\nPassword :", password)
print("Changes  :", obj.strength)
