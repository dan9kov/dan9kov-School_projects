def to_2(n):
    if n == 0:
        return '0'
    s = ''
    while n > 0:
        s = str(n % 2) + s
        n //= 2
    return s

def iz_3(x):
    cnt = 0
    s = str(x)
    for i in range(len(s)):
        cnt += int(s[len(s) - i - 1]) * 3 ** i
    return cnt

def iz_2(x):
    cnt = 0
    s = str(x)
    for i in range(len(s)):
        cnt += int(s[len(s) - i - 1]) * 2 ** i
    return cnt

def iz_p(x, p):
    cnt = 0
    s = x
    a = 0
    for i in range(len(s)):
        if (s[len(s) - i - 1] == "A"):
            a = 10
        elif (s[len(s) - i - 1] == "E"):
            a = 14
        elif (s[len(s) - i - 1] == "F"):
            a = 15
        elif (s[len(s) - i - 1] == "D"):
            a = 13
        elif (s[len(s) - i - 1] == "H"):
            a = 17
        else:
            a = int(s[len(s) - i - 1])
        cnt += a * p ** i
    return cnt

# mx = 0
# ind = 0
# for n in range(0, 1000):
#     x = to_3(n)
#     r = ""
#     if (n % 3 == 0):
#         r = str(x) + str(x)[len(x) - 2:]
#     else:
#         os = to_3((n % 3 - 1) * 3)
#         r = str(x) + str(os)
#     if (int(iz_3(r)) >= mx and int(iz_3(r)) <= 200):
#         mx = int(iz_3(r))
#         ind = n
# print(mx, ind)
i = 18
while (True):
    if (iz_p("22A12E", i) + iz_p("2F1391", i) - iz_p("1H05D0", i)) % 19 == 0:
        print((iz_p("22A12E", i) + iz_p("2F1391", i) - iz_p("1H05D0", i)) // 19)
        break
    i += 1