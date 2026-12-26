class Lucky:
    def getLucky(self, s, k):
        
        num = ""
        
        for i in s:
            num += str(ord(i) - ord('a') + 1)

        for _ in range(k):
            sm = 0
            for d in num:
                sm += int(d)
            num = str(sm)
        
        return int(num)

s = input('Enter the String: ')
k = 1
obj = Lucky()
n = obj.getLucky(s, k)
print(n)
