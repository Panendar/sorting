def factorial(n):
    a = 1
    i = 2
    while(i<=n):
        a = a*i
        i+=1
    return a

print(factorial(6))


def rec_factorial(n):
    if n == 0:
        return 1
    return n * rec_factorial(n - 1)

num =5
print(factorial(num))

def get_cube_points(n):
    count =0
    for i in range(1,n-1):
        for j in range(n+1):
            if i **3 + j**3 == n:
                count += 1
    return count
print(get_cube_points(28))