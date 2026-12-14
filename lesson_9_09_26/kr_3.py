def f(a, end):
    if (a > end):
        return 0
    if (a == end):
        return 1
    cnt = 0
    if (a % 2 == 0):
        cnt = a + 1
    else:
        cnt = a + 2
    return f(a + 1, end) + f(cnt, end) + f(a * 2, end)

print(f(3, 9) * f(9, 17) * f(17, 25))