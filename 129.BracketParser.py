class BracketParser:
    def __init__(self, string: str, parseList: list[list[str]]):
        self.string = string
        self.parseList = parseList

    def evaluate(self) -> str:
        a = self._lister(self.string)
        b = self._dictionary(self.parseList)

        i = 0
        while i < len(a):
            if a[i] == '(':
                key = a[i + 1]
                a[i + 1] = b.get(key, '?')
                a.pop(i)
            else:
                i += 1

        return "".join(a)

    def _lister(self, s: str) -> list:
        result = []
        temp = ""

        for c in s:
            if c == '(':
                if temp:
                    result.append(temp)
                    temp = ""
                result.append("(")
            elif c == ')':
                if temp:
                    result.append(temp)
                    temp = ""
            else:
                temp += c

        if temp:
            result.append(temp)

        return result

    def _dictionary(self, arr: list[list[str]]) -> dict:
        return {i[0]: i[1] for i in arr}

    def __str__(self) -> str:
        return f"BracketParser(string={self.string!r}, parseList={self.parseList})"

    def __repr__(self) -> str:
        return self.__str__()


def main():
    s = input("Enter Parsed String: ")

    n = int(input("Enter number of key-value pairs: "))
    parseList = []
    for _ in range(n):
        entry = input("Enter key and value (space-separated): ").split()
        parseList.append(entry)

    parser = BracketParser(s, parseList)
    print("Result:", parser.evaluate())


main()













"""
class Solution:
    def evaluate(self, s: str, d: List[List[str]]) -> str:
        return s.replace('(','{d[').replace(')',']}').format(d=defaultdict(lambda:'?',d))
        return re.sub(r'\((\w+)\)',lambda m,d=dict(d):d.get(m[1],'?'),s)
"""

'''
class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        res = []
        mapping = {}
        for u, v in knowledge:
            mapping[u] = v
        
        started = False
        mapString = []
        for c in s:
            if not started:
                if c == "(":
                    started = True
                else:
                    res.append(c)
            elif c == ")":
                newString = "".join(mapString)
                if newString in mapping:
                    res.append(mapping[newString])
                else:
                    res.append("?")
                started = False
                mapString = []
            else:
                mapString.append(c)
        
        return "".join(res)
            
'''