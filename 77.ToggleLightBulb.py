def Toggle(bulbs):
    switchboard = {}
    for bulb in bulbs:
        if bulb in switchboard:
            switchboard[bulb] = not switchboard[bulb]
        else:
            switchboard[bulb] = 1
    onbulbs = []
    for b in switchboard:
        if switchboard[b] == 1:
            onbulbs.append(b)
    onbulbs.sort()
    return onbulbs

def main():
    bulbs = list(map(int, input("Enter the Bulbs: ").rstrip().split()))
    onbulbs = Toggle(bulbs)
    for i in onbulbs:
        print(i,end=" ")
        print()

if __name__ == "__main__":
    main()
