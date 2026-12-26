def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        d1 = {}
        d2 = {}
        for i in s:
            d1[i] = d1.get(i, 0) + 1
        for i in t:
            d2[i] = d2.get(i, 0) + 1
        return d1 == d2
string1 = input("Enter First string: ")
string2 = input("Enter Second String:")
print(isAnagram(string1, string2))
