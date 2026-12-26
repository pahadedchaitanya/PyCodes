R = 7.35
def SimpleInterest(P,T):
    global R
    SI = (P*R*T)/100
    return SI

P = float(input("Enter Principle Amount: "))
T = int(input("Enter Time Period: "))
SI = SimpleInterest(P,T)
print(f"Simple Interest: {SI}")
Tamt = SI + P
print(f"Total Amount: {Tamt}")
