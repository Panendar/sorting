# BASIC APPROACH
num = input("Enter the number: ")
total = 0
try:
    num = int(num)
    i = 1
    while i <= num:
        total = total + i
        i = i +1
    print(total)
except ValueError:
    print("Invalid input, Enter the valid Integer")



# USING RECURSION
def total_sum(n):
    if n == 1:
        return 1
    return n + total_sum(n-1)

if __name__ == "__main__":
    print(total_sum(num))



# FORMULA BASED (n = (n+1)/2)
def formula_based(n):
    return n * (n+1)//2

if __name__ =="__main__":
    print(formula_based(num))