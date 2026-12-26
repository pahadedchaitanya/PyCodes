class Element:
    def __init__(self, iterator):
        self.ele = self.majorityElement(iterator)

    def majorityElement(self, A):
        candidate = None
        count = 0

        for num in A:
            if count == 0:
                candidate = num
            if num == candidate:
                count += 1
            else:
                count -= 1

        return candidate


def main():
    arr = list(map(int, input("Enter the Numbers: ").rstrip().split()))
    element = Element(arr)
    print(element.ele)


main()