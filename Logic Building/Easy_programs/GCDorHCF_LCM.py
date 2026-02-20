def GCD(a,b):
    factors_a = []
    factors_b = []
    for i in range(1,a+1):
        if a % i == 0:
            factors_a.append(i)
    for j in range(1,b+1):
        if b % j == 0:
            factors_b.append(j)
    gcd = 1
    for i in range(len(factors_a)):
        for j in range(len(factors_b)):
            if factors_a[i] == factors_b[j]:
                gcd = factors_a[i]
    return gcd

print(GCD(36,60))

def gcd(a,b):
    result = min(a,b)
    while result >0:
        if a % result ==0 and b % result ==0:
            break
        result -=1
    return result

print(gcd(20,28))

#OPTIMIZED EUCLIDEAN FORMULA
def op_euc(a,b):
    return a if b == 0 else op_euc(b, a%b)

print(op_euc(36,60))


## JUST RANDOM QUESTION 
# def chem_sum():
#     num_chem = input("Enter the no.of elements:")
#     chem_list = []
#     inp_chem = input("Enter the Elements").split(" ")
#     for i in inp_chem:
#         chem_list.append(int(i))                        #NOTICE WHERE TO CONVERT
#     # chem_list = list(map(int, inp_chem))

#     sum = 0
#     for i in range(len(chem_list)):
#         for j in range(i+1, len(chem_list)):
#             if chem_list[i] + chem_list[j]> sum:
#                 sum = chem_list[i] + chem_list[j]
#     print(sum)

# chem_sum()


def LCM(a, b):
    lcm = max(a, b)

    while True:
        if lcm % a == 0 and lcm % b == 0:
            return lcm
        lcm += 1

print(LCM(16,28))
