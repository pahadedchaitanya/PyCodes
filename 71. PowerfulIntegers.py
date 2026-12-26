class PowerfulIntegers:
    def powerfulIntegers(self, x, y, bound):
        s = set()
        i = 1
        while i <= bound:
            j = 1
            while i + j <= bound:
                s.add(i + j)
                if y == 1:
                    break
                j *= y
            if x == 1:
                break
            i *= x
        return list(s)


pi = PowerfulIntegers()

answer = pi.powerfulIntegers(1, 3, 5)
print(answer)
