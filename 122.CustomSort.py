class CustomSort:
    def __init__(self, order, string):
        self.order = order
        self.string = string

        self.orderedString = self.sort(self.order, self.string)

    def sort(self, order, s):
        # result = list(s)
        # result.sort(key=lambda c: order.index(c) if c in order else len(order))
        # return ''.join(result)

        ans = []
        norm = []

        for ch in s:
            if ch in order:
                ans.append(ch)
            else:
                norm.append(ch)

        result = []

        for ch in order:
            for x in ans:
                if x == ch:
                    result.append(x)

        norm.sort()

        result.extend(norm)

        return ''.join(result)




a = input("Enter Custom Order: ")
b = input("Enter String: ")
sorting = CustomSort(a,b)
print(sorting.orderedString)

