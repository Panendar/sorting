num = input("Enter a number: ")

try:
    num = int(num)
    if num % 2 == 0:
        print(f"{num} is a even number.")
    else:
        print(f"{num} is a odd number.")
except ValueError:
    print("Invalid input. Please enter a valid integer.")
