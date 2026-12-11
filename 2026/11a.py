import sys
from datetime import datetime

input = sys.stdin.read().strip()
inputPart1 = input.splitlines()

COND_GT_LHS = lambda n: lambda a: a > n
COND_GT_RHS = lambda n: lambda a: n > a
COND_LT_LHS = lambda n: lambda a: a < n
COND_LT_RHS = lambda n: lambda a: n < a
ADDI = lambda b: lambda a: a+b
SUBI_LHS = lambda b: lambda a: a-b
SUBI_RHS = lambda b: lambda a: b-a

INV_ADDI = lambda b: lambda a: a-b
INV_SUBI_LHS = lambda b: lambda a: a+b
INV_SUBI_RHS = lambda b: lambda a: b-a
iRules = []
hRules = []
oRules = []

#ACC = 2026
for line in inputPart1:
    line = line.removeprefix("acc = ")
    parts = line.split(' if ')
    hRules.append(parts)
    #print(parts)
    additives = parts[0].split(' ')
    addition = None
    iAddition = None
    if additives[1] == '+':
        if additives[0] == 'acc':
            addition = ADDI(int(additives[2]))
            iAddition = INV_ADDI(int(additives[2]))
        if additives[2] == 'acc':
            addition = ADDI(int(additives[0]))
            iAddition = INV_ADDI(int(additives[0]))
    if additives[1] == '-':
        if additives[0] == 'acc':
            addition = SUBI_LHS(int(additives[2]))
            iAddition = INV_SUBI_LHS(int(additives[2]))
        if additives[2] == 'acc':
            addition = SUBI_RHS(int(additives[0]))
            iAddition = INV_SUBI_RHS(int(additives[0]))
    assert addition is not None
    assert iAddition is not None

    condition = None
    if len(parts) == 2:
        cps = parts[1].split(' ')
        if cps[1] == '<':
            if cps[0] == 'acc':
                condition = COND_LT_LHS(int(cps[2]))
            if cps[2] == 'acc':
                condition = COND_LT_RHS(int(cps[0]))
        if cps[1] == '>':
            if cps[0] == 'acc':
                condition = COND_GT_LHS(int(cps[2]))
            if cps[2] == 'acc':
                condition = COND_GT_RHS(int(cps[0]))

    iRules.append([iAddition, condition])
    rule = [addition, condition]
    oRules.append([addition, condition])
    #if condition is None:
    #    ACC = addition(ACC)
    #elif condition(ACC):
    #    #print([condition, ACC])
    #    ACC = addition(ACC)
    #print(ACC)

def resolve(rule, n):
    addition, condition = rule
    if condition is None:
        n = addition(n)
    elif condition(n):
        n = addition(n)
    return n

def part1(c, rules):
    for rule in rules:
        c = resolve(rule, c)
    return c

print(f'P1: {part1(2026, oRules)}')
print(f'======')
print(2026)

possi = set()
now1 = datetime.now()
cur = 0
possi.add(2026)
hRules.reverse()
rRules = oRules[::-1]
for cur, rule in enumerate(reversed(iRules)):
#    print(f'{hRules[cur]}')
    iAddition, condition = rule

    newPossi = set()
    for p in possi:
        kernel = iAddition(p)
#        print([p, kernel, p == resolve(rRules[cur], kernel)])
        if condition is None:
#            print(f'  adding: {[kernel, part1(kernel, oRules[-cur-1:])]}')
            newPossi.add(kernel)
        else:
            if not condition(p):
                newPossi.add(p)
#                print(f' adding: {[p, part1(p, oRules[-cur-1:])]}')
            if condition(kernel):
#                print(f' adding: {[kernel, part1(kernel, oRules[-cur-1:])]}')
                newPossi.add(kernel)
            

    possi = newPossi
    now2 = datetime.now()
    print(f'{hRules[cur]}, {list(possi)[0:20]}')
    print(f'Rule: {cur:3} Elapsed {now2-now1} Possibilities: {len(possi)}')
    #now1 = now2
    if cur > 15: break

print(f'P2: {len(possi)}')

argh = [part1(p, oRules) for p in list(possi)]
#print(argh)
