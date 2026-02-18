# STRING CONVERSION
def using_string(n):
    str_n = str(n)
    sum = 0

    for i in str_n:
        sum += int(i)
    return sum
str_num = input("Enter the number: ")
try:
    str_num = int(str_num)
    print(using_string(str_num))
except ValueError:
    print("Invalid Input...\t Enter only integers")


# DIGIT EXTRACTION

def sum_of_digits(n):
    sum = 0
    while n != 0:
        last = n % 10       # extract last digit
        sum += last
        n //= 10             # remove the element
    return sum

num = input("Enter the number: ")
try:
    num = int(num)
    print(sum_of_digits(num))
except ValueError:
    print("Invalid Input...\t Enter only integers")


# Using recursion
def sum_digits(n):
    if n==0:
        return 0
    return n % 10 + sum_digits(n // 10)
number = input("Enter the number: ")
try:
    number = int(number)
    print(sum_digits(number))
except ValueError:
    print("Invalid Input...\t Enter only integers")