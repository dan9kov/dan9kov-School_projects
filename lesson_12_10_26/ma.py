r = 0
sm = 0
ind = 0
for n in range(1000, 0, -1):
    r = bin(n)[2:]
    sm = 0
    for i in r:
        if (int(i) == 1):
            sm += 1
        
    if (sm % 2 == 0):
        r = r + '11'
    else:
        r = r + '00'
    r = int(r, 2)
    if (r > 54):
        ind = r
print(ind)
