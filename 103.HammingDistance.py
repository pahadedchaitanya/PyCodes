class HamDistClass:
    def totalHammingDistance(self, nums: list(int)) -> int:
        ans = 0
        n = len(nums)
        for bit in range(32):
            ones = 0
            for num in nums:
                if num & (1 << bit):
                    ones += 1
            zeros = n - ones
            ans += ones * zeros
        return ans
    
s = HamDistClass()
print(s.totalHammingDistance(list(map(int, input("Enter Distances: ").split()))))
