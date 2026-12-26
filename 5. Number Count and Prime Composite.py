def is_prime(n):
    if n < 2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            return False
        return True
prime_count = 0
composite_count = 0
print("Enter \"-1\" to end the secanning")
while True:
    num = int(input("Enter a Number: "))
    if num == -1:
        break
    if num > 1:
        if is_prime(num):
            prime_count += 1
        else:
            composite_count += 1
print(f"Prime Numbers: {prime_count}")
print(f"Composite Numbers: {composite_count}")
