
b0 = lambda n: n / 2
print(b0(9))

b1 = lambda n: n * 10 + 9
b2 = lambda n: n * 9
b3 = lambda n: n // 2
b4 = lambda n: int(str(n).replace("1", "9"))
b5 = lambda n: int(oct(n)[2:])
b6 = lambda n: n // 10

print(b1(0))

all = set()

inter = 0

B = [b1, b2, b3, b4, b5, b6]

for x in B:
    for y in B:
        for z in B:
            all.add(x(y(z(0))))

print(sorted(all))

part1 = 0

for a in all:
    part1 += a

print(part1)

all2 = set()

un = [ 0 ]

while len(un) > 0:
    cur = un[0]
    un = un[1:]
    for op in B:
        inter = op(cur)
        if (inter > 9999):
            continue
        if not inter in all2:
            all2.add(inter)
            un.append(inter)

part2 = 0
for a in all2:
    part2 += a
print(part2)
