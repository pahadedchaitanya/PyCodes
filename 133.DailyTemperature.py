class Temperature:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        result = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev = stack.pop()
                result[prev] = i - prev

            stack.append(i)

        return result

def main():
    t = Temperature()
    temps = list(map(int, input("Enter the Temperatures: ").rstrip().split()))
    print(*t.dailyTemperatures(temps))

main()