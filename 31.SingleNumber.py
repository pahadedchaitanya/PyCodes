class SingleNumber:
    def singlenumber(self, nums):
        numdict = {}
        for n in nums:
            c = 0
            for i in nums:
                if n == i:
                    c += 1
            numdict[n] = c

        for j in nums:
            if numdict[j] == 1:
                return j

nums = list(map(int, input().split()))
a = SingleNumber()
r = a.singlenumber(nums)
print(r)
