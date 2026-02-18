def close_num(n,m):
    closest = 0
    min_difference = float('inf')

    #check numbers around n
    for i in range( n - abs(m), n + abs(m) +1):    # abs absolute value abs(-5) =5, abs(3) =3
        if i % m == 0:
            difference = abs(n-i)

            if difference < min_difference or (difference == min_difference and abs(i) > abs(closest)):
                closest = i
                min_difference = difference
            
    return closest

if __name__ == "__main__":
    n = 13
    m = 4
    print(close_num(n,m))


# USING QUOTIENT
def closest_number(n, m):
    q = n // m 
    n1 = m * q
    if (n * m) > 0:
        n2 = m * (q + 1)
    else:
        n2 = m * (q - 1)
    if abs(n - n1) < abs(n - n2):
        return n1
    else:
        return n2
try:
    a = int(input("Enter the a number: "))
    b = int(input("Enter the b number: "))
    print("Closest number:", closest_number(a, b))
except ValueError:
    print("Invalid input. Enter integers only.")