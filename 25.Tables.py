table = int(input("Number till you want the tables Maximum lowest 456-digit: "))
if table <= 10000:
    for start in range(1, table + 1, 21):
        end = min(start + 21, table + 1)

        for i in range(1, 11):
            for j in range(start, end):
                print(f"{i * j:6}", end="")
            print()

        print()
else: print("Computation Power got at limits")
