num = input("Enter a number: ")

try:
    num = int(num)
    print(f"Multiplication table for {num}:")
    for i in range(1,11):
        print(f"{num} * {i} = {num*i}")
except ValueError:
    print("Invalid Input, Enter the valid integer")
