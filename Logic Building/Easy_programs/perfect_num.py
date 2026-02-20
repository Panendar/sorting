def perfect_num(n):
    factors = []
    for i in range(1,n):
        if n % i == 0:
            factors.append(int(i))
    sum = 0
    for i in range(len(factors)):
        sum +=factors[i]
    if sum == n:
        return True
    return False

print(perfect_num(6))
print(perfect_num(15))