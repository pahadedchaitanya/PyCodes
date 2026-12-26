class FairCandyExchange:
    def fairCandySwap(self, aliceSizes: list[int], bobSizes: list[int]) -> List[int]:
        target = (sum(aliceSizes)-sum(bobSizes))//2

        for i in set(aliceSizes):
            if i-target in set(bobSizes):
                return [i,i-target]

b = FairCandyExchange()
alice = list(map(int, input("Enter Alice Candies: ").split()))
bob = list(map(int, input("Enter Bob Candies: ").split()))
print(*b.fairCandySwap(alice, bob))
