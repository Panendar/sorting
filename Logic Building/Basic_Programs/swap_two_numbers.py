#USING THIRD VARIABLE
a = input("Enter 1st number: ")
b = input("Enter 2nd number: ")

# without third variable
num1 = a
num2 =b
num1, num2 = num2, num1
print(f"num1={num1}, num2={num2}")

try:
    a = int(a)
    b = int(b)
    print(f"Before SWAP= a={a}, b={b}")
    temp = a
    a = b
    b = temp
    print(f"After Swap = a={a}, b={b}")

except ValueError:
    print("Invalid Input")

