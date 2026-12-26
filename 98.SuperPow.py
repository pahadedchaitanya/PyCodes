class Power(object):
    def superPow(self, a, b):
        n = ""
        for i in b:
            n += str(i)
        num = int(n)
        res = (a**num) % 1337
        return res
obj = Power()
obj = obj.superPow(2,[3])
print(obj)