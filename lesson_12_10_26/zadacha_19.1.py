def f(a, b, m):
    if (a + b >= 133):
        return m % 2 == 0
    if m == 0:
        return 0
    arr = [f(a + 4, b, m - 1), f(a, b + 4, m - 1), f(a * 2, b, m - 1), f(a, b * 2, m - 1)]
    return any(arr) if (m - 1) % 2 == 0 else any(arr)
print(19, [s for s in range(1, 116) if f(17, s, 2)])
print(20, [s for s in range(1, 124) if not f(17, s, 1) and f(17, s, 3)])
print(21, [s for s in range(1, 124) if f(17, s, 4) or f(17, s, 2)])