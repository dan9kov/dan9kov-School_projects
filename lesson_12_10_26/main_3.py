r = 0
sm = 0
ind = 0
for n in range(10, 100):
    r = n
    sm = ""
    for i in str(r):
        a = bin(int(i))[2:]
        sm += '0' * (4 - len(a)) + a
    b = ""
    for i in sm:
        if (i == "1"):
            b += "0"
        else:
            b += "1"
    r = int(b, 2)
    if (r == 151):
        ind = n
print(ind)
