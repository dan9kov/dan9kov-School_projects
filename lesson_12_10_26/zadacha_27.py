def center(claster):
    cheb = []
    for c1 in claster:
        cheb.append([sum(max(abs(c1[0] - c2[0]), abs(c1[1] - c2[1])) for c2 in claster), c1])
    return min(cheb)

f = open("27-25a.txt")
clasters = [[] for i in range(2)]
for s in f:
    s = s.replace(',', '.').split()
    x, y = float(s[0]), float(s[1])
    if y < 5:
        clasters[0].append((x, y))
    else:
        clasters[1].append((x, y))
t1 = center(clasters[0])
t2 = center(clasters[1])
print(t1)
print(t2)
print((t1[1][0] + t2[1][0]) / 2 * 10000)


f = open("27-25b.txt")
clasters = [[] for i in range(3)]
for s in f:
    s = s.replace(',', '.').split()
    x, y = float(s[0]), float(s[1])
    if y < -2.5:
        clasters[0].append((x, y))
    elif x < 3.1:
        clasters[1].append((x, y))
    else:
        clasters[2].append((x, y))
t1 = center(clasters[0])
t2 = center(clasters[1])
t3 = center(clasters[2])
print(t1)
print(t2)
print(t3)
print((t1[1][0] + t2[1][0] + t3[1][0]) / 3 * 10000)