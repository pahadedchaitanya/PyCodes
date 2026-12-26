class LetterDecoder:
    @staticmethod
    def numdecodings(s: str) -> int:
        n = len(s)
        if n == 0 or s[0] == '0':
            return 0

        dp = [0] * (n + 1)
        dp[n] = 1

        if s[n - 1] != '0':
            dp[n - 1] = 1
        else:
            dp[n - 1] = 0

        for i in range(n - 2, -1, -1):
            if s[i] == '0':
                dp[i] = 0
            else:
                dp[i] = dp[i + 1]
                if 10 <= int(s[i:i + 2]) <= 26:
                    dp[i] += dp[i + 2]
        return dp[0]

def main():
    s = input("Enter numbers: ")
    ldr = LetterDecoder()
    print(ldr.numdecodings(s))
main()