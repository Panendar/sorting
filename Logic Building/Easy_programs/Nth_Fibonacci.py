def Nth_fibonacci_num(n):
    if n <=1:
        return n
    
    curr = 0
    prev_1 = 1
    prev_2 = 0

    for i in range(2, n+1):
        curr = prev_1 + prev_2

        prev_2 = prev_1
        prev_1 = curr

    return curr

print(Nth_fibonacci_num(7))


# USING RECURSION
def recursion(n):
    if n <=1:
        return n
    
    return recursion(n -1) + recursion(n -2)

print(recursion(7))