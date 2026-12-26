string = input("Enter a String: ")
char = input("Enter the character to count: ")
count = 0
for c in string:
	if c == char:
		count += 1
rev_string = string[::-1]
print(f"Occurence of '{char}': {count}")
print(f"Reverse String: {rev_string}")