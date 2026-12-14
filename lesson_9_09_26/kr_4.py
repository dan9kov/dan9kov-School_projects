import sys
sys.setrecursionlimit(1000000)

def iz_troich(a):
    cnt = 0
    a = str(a)
    n = len(a)
    for i in range(n):
        cnt += int(a[i]) * 3 ** (n - i - 1)

    return cnt

def v_troich(a):
    s = ""
    while (a >= 3):
        s += str(a % 3)
        a = a // 3
    s += str(a)
    return int(s[::-1])
    
    
def f(a, end):
    if (a < end):
        return 0
    if (a == end):
        return 1
    cnt = 0
    cnt += f(iz_troich(v_troich(a) - 2), end)
    if (v_troich(a) % 10 != 0):
        cnt += f(iz_troich(v_troich(a) // 10 * 10), end)
    return cnt

print(f(iz_troich(212), iz_troich(10)))