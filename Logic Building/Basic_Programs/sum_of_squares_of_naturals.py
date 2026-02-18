num = input("Enter the number: ")
total = 0
try:
    num = int(num)
    i = 1
    while i<=num:
        total = total +(i * i)
        i = i + 1
    print(total)
except ValueError:
    print("Invalid input")


# RECURSSION
def square_sum(n):
    if n == 1:
        return 1
    return (n * n) + square_sum(n-1)

if __name__ == "__main__":
    print(square_sum(num))

#using Formula
# n(n+1)(2n+1) / 6

def formula(n):
    return (n * (n+1) * (2*n+1)) // 6
if __name__ =="__main__":
    print(formula(num))