def Occurence(haystack: str, needle: str) -> str:
    n = len(haystack)
    m = len(needle)

    for i in range(0,n-m+1):
        if haystack[i:i + len(needle)] == needle:
            return i
    return -1

def main():
    haystack = input("Enter the Haystack string: ")
    needle = input("Enter the Needle string: ")
    index = Occurence(haystack.lower(), needle.lower())
    print(f"First Index is {index}.")
main()