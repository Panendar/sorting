def valid(a,b,c):
    if (a+b <=c) or (b+c <=a) or (c+a<=b):
        return False
    return True
# a = 7
# b = 10
# c = 5
# if valid(a, b, c):
#     print("Valid") 
# else:
#     print("Invalid")
a = 1
b = 10
c = 12 
if valid(a, b, c):
    print("Valid") 
else:
    print("Invalid")