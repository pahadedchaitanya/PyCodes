class countBitsOnes(object):
    def dtob(self, num):
        bi = format(num, 'b')
        return str(bi)

    def countBits(self,n):
        ans = []
        for i in range(n+1):
            bits = self.dtob(i)
            c = 0
            for j in bits:
                if j == '1': c+=1
            ans.append(c)
        return ans

def main():
    object = countBitsOnes()
    onesarray = object.countBits(7)
    print(onesarray)

if __name__ == '__main__':
    main()

