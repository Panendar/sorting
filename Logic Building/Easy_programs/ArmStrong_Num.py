def armstrong(n):
    num = str(n)
    power = len(num)
    sum = 0
    for i in range(power):
        sum += int(num[i]) ** power
    if sum == n:
        return True
    return False

print(armstrong(153))
print(armstrong(123))