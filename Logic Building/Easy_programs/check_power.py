def is_pow(x,y):
    if y ==1:
        return True
    if x == 0:
        return y ==0
    if x == 1:
        return y == 1
    value = x
    while value < y:
        value *= x
    return value == y

print(is_pow(10,1)) 

def is_power(x, y):

    if y == 1:
        return True

    while y % x == 0:
        y = y // x

    return y == 1
print(is_power(8,3))

import math
def isPower(x, y) :
    res1 = math.log(y) / math.log(x)
    return res1 == math.floor(res1)

print(isPower(2, 128))