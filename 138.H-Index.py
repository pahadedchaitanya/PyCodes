class HIndex:
    def __init__(self, citations):
        self.h = self.hIndex(citations)

    def hIndex(self, citations: list[int]) -> int:
        citations.sort()

        for i in range(len(citations)):
            h = len(citations) - i
            if citations[i] >= h:
                return h
        return 0

def main():
    citations = list(map(int, input("Enter the no. of citations for each research paper: ").rstrip().split()))
    idx = HIndex(citations)
    print(idx.h)

main()