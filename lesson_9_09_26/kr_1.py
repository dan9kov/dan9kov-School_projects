def f(a, end):
    if (a > end):
        return 0
    if (a == end):
        return 1
    sm = 0
    if (a + 1 != 10 and a + 1 != 15):
        sm += f(a + 1, end)
    if (a + 2 != 10 and a + 2 != 15):
        sm += f(a + 2, end)
    if (a + 3 != 10 and a + 3 != 15):
        sm += f(a + 3, end)
    return sm

print(f(5, 11) * f(11, 18))