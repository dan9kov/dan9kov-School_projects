def f(a, end, comand=0):
    if (a > end):
        return 0
    if (a == end):
        return 1
    s = bin(a)
    cnt = 0
    for i in s:
        if (i == '1'):
            cnt += 1
    
    return f(a + 1, end) + f(a + cnt, end)

print(f(102, 500, 0))