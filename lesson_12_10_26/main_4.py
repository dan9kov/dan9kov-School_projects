def f(n, s):
    r = ''
    while (n > 0):
        r = str(n % s) + r
        n //= s
    return r

r = 0
mx = 0
ind = 0
for n in range(1, 100000):
    x = f(n, 7)
    sm = 0
    for i in x:
        if (i == '2'):
            sm += 1
    if (sm % 2 == 0):
        x = '555' + x
    else:
        x = '1' + x
    r = int(x, 7)
    if (mx <= r and r < 3799):
        mx = r
        ind = n
print(ind)