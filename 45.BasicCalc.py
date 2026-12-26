class Calculator(object):
    def calculate(self, s):

        stack = []
        num = 0
        sign = '+'

        for i in range(len(s)):

            if s[i].isdigit():
                num = num * 10 + int(s[i])

            if s[i] in "+-*/" or i == len(s) - 1:

                if sign == '+':
                    stack.append(num)

                elif sign == '-':
                    stack.append(-num)

                elif sign == '*':
                    stack.append(stack.pop() * num)

                elif sign == '/':
                    stack.append(int(stack.pop() / num))

                sign = s[i]
                num = 0

        return sum(stack)

def main():
    expression = input("Enter expression: ")
    calc = Calculator()
    ans = calc.calculate(expression)
    print(ans)

if __name__ == "__main__":
    main()