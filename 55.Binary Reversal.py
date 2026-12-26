class ReverseBits(object):
    def decimalTobinary(self, num):
        d = int(num)
        bi = format(d, '032b')
        return bi

    def binaryTodecimal(self,binary):
        decimal = 0
        power = len(binary) - 1
        for d in binary:
            if (d == '0' or d == '1'):
                decimal += int(d)*(2**power)
                power -= 1
        return decimal

    def reverseBits(self, n):
        nb = self.decimalTobinary(n)
        rnb = str(nb)[::-1]
        rn = self.binaryTodecimal(rnb)
        return rn

rb = ReverseBits()
ans = rb.reverseBits(43261596)
print(ans)

