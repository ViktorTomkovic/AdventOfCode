import sys

input = sys.stdin.read().strip()
LL = 0
for line in input.splitlines():
    L = len(line)
    LL = max(L, LL)

print(LL)

def minInstructions(word):
    if len(set(word)) == 1:
        return 1
    for r in range(len(word)):
        divider = r + 1
        #print([word, divider])
        M = {}
        possible = True
        for index, letter in enumerate(word):
            if letter == "?" or not possible:
                continue
            modulo = index % divider
            if modulo in M and letter != M.get(index % divider):
                possible = False
                continue
            M[index % divider] = letter
        # print([r, M])
        if possible:
            return r + 1
    return "impossible"
    #for divider in len(word):

part1 = 0
for line in input.splitlines():
    L = len(line)
    LL = max(L, LL)
    minIns = minInstructions(line)
    print([line, minIns])
    part1 += minIns

print(LL)
print(part1)

joined = "".join(input.splitlines())
print(joined)
print(minInstructions(joined))

