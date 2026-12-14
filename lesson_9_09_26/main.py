def f(a, end, comand):
    if (a > end):
        return 0
    if (a == end):
        return 1
    s = str(a).replace('1', '3')
    sm = 0
    if (comand != 1):
        sm += f(a + 1, end, 1)
    if (comand != 2):
        sm += f(a + 3, end, 2)
    if ('1' in str(a) and comand != 3):
        sm += f(int(s), end, 3)
    return sm

print(f(11, 94, 0))