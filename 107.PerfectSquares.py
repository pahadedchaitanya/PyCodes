from math import inf

class PerfectSquares:
    def __init__(self, n):
        n = int(n)
        self.answer = self.numSquares(n)

    def numSquares(self, n):
        dp = [inf] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            j = 1
            while j * j <= i:      # <-- should be i, not 1
                dp[i] = min(dp[i], dp[i - j * j] + 1)
                j += 1

        return dp[n]


def main():
    n = input("Enter Number: ")
    ps = PerfectSquares(n)
    print(ps.answer)

main()