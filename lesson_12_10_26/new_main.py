# for x in range(0, 2):
#     for y in range(0, 2):
#         for w in range(0, 2):
#             for z in range(0, 2):
#                 if not (x == y and not z) and (y == x and not w):
#                     print(x, y, w, z)


# arr = [["К", 0], ["О", 1], ["Б", 2], ["У", 3], ["Р", 4], ["А", 5]]
# cnt = 0
# for a in arr:
#     for b in arr:
#         for c in arr:
#             for d in arr:
#                 for e in arr:
#                     for f in arr:
#                         if (a != b != c != d != e != f and a[1] % 2 != b[1] % 2
#                             and b[1] % 2 != c[1] % 2 and c[1] % 2 != d[1] % 2 and d[1] % 2 != e[1] % 2
#                             and e[1] % 2 != f[1] % 2):
#                             cnt += 1
# print(cnt)

# import sys

# sys.setrecursionlimit(900000000)

# def f(n):
#     if (n >= 2025):
#         return n
#     print(n)
#     return f(n + 1) - f(n + 2) + 7
    
# print(f(15) - f(24))

for n in range(5, 100000):
    r = bin(n)[2:]
    x = len(r) // 2
    if (len(r) % 2 != 1):
        if (r[x] == '0'):
            r = r[:x] + '1' + r[x + 1:]
        else:
            r = r[:x] + '0' + r[x + 1:]
    else:
        if (r[x] == '0'):
            r = r[:x] + '1' + r[x + 1:]
        else:
            r = r[:x] + '0' + r[x + 1:]
        if (r[x] == '0'):
            r = r[:x - 1] + '1' + r[x:]
        else:
            r = r[:x - 1] + '0' + r[x:]
    r = int(r, 2)
    if (r > 100 and r < n):
        print(n)
        break
# n = 6
# r = bin(n)[2:]
# print(r)
# x = len(r) // 2
# if (len(r) % 2 != 1):
#     if (r[x] == '0'):
#         r = r[:x] + '1' + r[x + 1:]
#     else:
#         r = r[:x] + '0' + r[x + 1:]
#     print(r)
# else:
#     if (r[x] == '0'):
#         r = r[:x] + '1' + r[x + 1:]
#     else:
#         r = r[:x] + '0' + r[x + 1:]
#     if (r[x] == '0'):
#         r = r[:x - 1] + '1' + r[x:]
#     else:
#         r = r[:x - 1] + '0' + r[x:]
#     print(r)
# print(r)