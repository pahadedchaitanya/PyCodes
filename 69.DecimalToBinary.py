def decimalTobinary(num):
    d = int(num)
    bi = format(d, 'b')
    return bi
print(decimalTobinary(7))