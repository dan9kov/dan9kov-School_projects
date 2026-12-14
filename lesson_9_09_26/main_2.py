from itertools import*
def f(x, y, w, z):
    return (z == (not x)) <= ((w <= (not y)) and (y <= x))

for a in product([0, 1], repeat=5):
    table = [(1, 1, 1, 0), (a[0], a[1], 0, 0), (a[2], 0, a[3], a[4])]
    if (len(table) == len(set(table))):
        for i in permutations('xywz'):
            if [f(**dict(zip(i, row))) for row in table] == [1, 0, 0]:
                print(i)