# SIMPLE METHOD
def is_prime(n):
    if n<=1:
        return False
    for i in range(2,n):
        if n % i == 0:
            return False
    return True
print("True") if is_prime(15) else print("False")
print("True") if is_prime(11) else print("False")

# OPTIMIZED CHECKING FROM 2 TO SquareRoot(n)
import math
def optimized(n):
    if n <=1:
        return False
    for i in range(2, int(math.sqrt(n))+1):
        if n % i == 0:
            return False
    return True
print("True") if optimized(56941) else print("False")


# Another Approach using 6K±1 method
import math
def approach(n):
    if n ==2 or n==3:
        return True
    elif n<=1 or n %2==0 or n%3==0:
        return False
    for i in range(5, int(math.sqrt(n))+1, 6): # with step 6
        if n % i ==0:
            return False
    return True
print(approach(7))