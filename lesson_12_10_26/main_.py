def to_SS(n, k):
    if n == 0:
        return '0'
    s = ''
    while n > 0:
        s = str(n % k) + s
        n //= k
    return s

def iz_SS(x, k):
    cnt = 0
    s = str(x)
    for i in range(len(s)):
        cnt += int(s[len(s) - i - 1]) * k ** i
    return cnt

def f(r):
    s = ""
    for i in r:
        if i == "1":
            s += '0'
        elif i == "0":
            s += '1'
        else:
            s += i
    return s

r = ''
sm = 0
mn = 0
for n in range(10000, -1, -1):
    r = to_3(n)
    sm = 0
    for j in r:
        sm += int(j)
    if (sm % 3 == 0):
        r = '10' + f(r)
    else:
        r = '22' + r[2:] + '101'
    if (iz_3(r) > 314):
        mn = n
print(mn)
