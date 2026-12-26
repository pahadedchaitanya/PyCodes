def findNthDigit(n):
#def findNthDigit(self, n):
    if n < 10:
        return n
    num = 10
    k = 0
    while True:
        numstr = str(num)
        for i in range(len(numstr)):
            temp = numstr[i]
            if (k+10) == n:
                return temp
            k = k + 1
        num = num + 1
class Solution:

    def findNthDigit(self, n):

        if n < 10:
            return n

        digit = 1
        count = 9
        start = 1

        while n > digit * count:

            n -= digit * count

            digit += 1
            count *= 10
            start *= 10

        num = start + (n - 1) // digit

        index = (n - 1) % digit

        return int(str(num)[index])

# f = findNthDigit(1000000000)
# print(f)


sol = Solution()
print(sol.findNthDigit(1010000))
