a = {}
with open("data/01.t", "r") as file:
    for line in file:
        n = int(line)
        a[n] = a.get(n, 0) + 1

#for k, v in a.items():
#    print(k, v)

b = sorted([(-value, key) for (key, value) in a.items()])
print(b)
#print(b[0][1] * b[1][1] * b[2][1])
print(b[-1][1] * b[-2][1] * b[-3][1])
