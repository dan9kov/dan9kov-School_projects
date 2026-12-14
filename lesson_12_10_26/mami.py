import sys

sys.setrecursionlimit(300000)

def f(x, e):
    if (x == e):
        return 1
    if (x < e):
        return 0
    if x % 2 == 0:
        return f(x - 2, e) + f(x // 2, e)
    else:
        return f(x - 2, e) + f(x - 3, e)
print(f(55, 3) - (f(55, 18) + f(18, 3)))
