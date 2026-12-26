import math
import time
import os

def isPower_there(expr):
    if "^" in expr:
        return True
    else:
        return False



def calculatePower(expr):
    x, y = map(float, expr.split("^"))
    return x ** y



def isRoot_there(exp):
    if "root" in exp:
        return True
    else:
        return False



def calculateRoot(expr):
    x, y = map(float, expr.split("root"))

    if x < 0:
        raise ImaginaryNumberError("Root of Negative number is Imaginary")   
    return x ** (1 / y)

def isPercentage_there(expr):
    if "%" in expr:
        return True
    else:
        return False

def calculatePercentEq(expr):
    operators = ["+", "-", "*", "/"]
    for op in operators:
        if op in expr:
            left, right = expr.split(op)
            left = float(left.strip())            
            right = right.strip().replace("%", "")
            percentage = float(right)/100

            if op == "+":
                return left + (left * percentage)
            elif op == "-":
                return left - (left * percentage)
            elif op == "*":
                return left * percentage
            elif op == "/":
                if percentage == 0:
                    raise ZeroDivisionError("Can't divide by zero percent.")
                return left / (left * percentage)




def resultProcessor(r):
    frac_part, int_part = math.modf(r)
    
    if frac_part == 0.0:
        return int(int_part)
    else:
        return r



def main():
    while True:
            expr = input()
            try:
                if isPower_there(expr):
                    result = calculatePower(expr)

                elif isRoot_there(expr):
                    result = calculateRoot(expr)

                elif isPercentage_there(expr):
                    result = calculatePercentEq(expr)

                else:
                    result = eval(expr)
                    
                result = resultProcessor(result)
                print(result)

            except:
                print("Invalid")
print("---------------------------------------------------------------------------------------------------------------")
main()
