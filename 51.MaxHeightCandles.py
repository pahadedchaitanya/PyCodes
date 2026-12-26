def birthdayCakeCandles(candles):
    candles.sort(reverse=True)
    max = candles[0]
    count = 0
    for candle in candles:
        if candle == max:
            count+=1
    return count

if __name__ == '__main__':
    candles_count = int(input().strip())
    candles = list(map(int, input().rstrip().split()))
    result = birthdayCakeCandles(candles)
    print(result)
