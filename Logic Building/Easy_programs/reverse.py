# USING STRING
def reverse(n):
    s = str(n)          # converting to string

    s = list(s)         # converting to list
    s.reverse()
    s = ''.join(s)

    return s

print(reverse("ps5"))
print(type(reverse("ps5")))

# USING LOOP
def reverse_loop(n):
    s = str(n)
    length = len(s)
    chars = list(s)   # renamed variable
    new_list = []
    for i in range(length):
        chars[i] = chars[length - i - 1]
        new_list.append(chars[i])
    result = ''.join(new_list)
    return result
print(reverse_loop("ps5"))


# USING DIGIT
def reverse_(n):
    s = 0
    while(n > 0):
        a = n % 10
        s = s * 10 + a
        n = n // 10
    return s
print(reverse_(1234))