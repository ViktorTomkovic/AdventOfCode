import sys
import math

input = sys.stdin.read().strip()
lines = input.splitlines()
SEED = lines[0].split(" ")[-1]
START = int(lines[1].split(" ")[-1])
LENGTH = int(lines[2].split(" ")[-1])
LSEED = len(SEED)
END = START + LENGTH

print([SEED, LSEED, START, LENGTH])

def findN(v):
    return math.floor(-0.5 + math.sqrt(0.25 + 2*v))
def lower(n):
    return (n)*(n+1)//2
def higher(n):
    return (n+1)*(n+2)//2
def findLetter(v):
    if v < LSEED:
        return SEED[v]
    vv = v - LSEED
    n = findN(vv)
    l = lower(n)
    h = higher(n) - 1
    fromH = h - vv
    fromL = l + fromH
    realIndex = n + fromH
    realLetter = None
    if realIndex < LSEED:
        realLetter = SEED[realIndex]
    else:
        realLetter = findLetter(realIndex)
    return realLetter

    #return [v, n, l, h, fromH, fromL, realLetter]

#A = []
#for i in range(END):
#    A.append(findLetter(i))
#print(A)

P1 = ""
for i in range(START, START+LENGTH):
    letter = findLetter(i-1)
    P1 += letter
print(P1)

BIG = 100000000000000

P1 = ""
for i in range(START + BIG, START + LENGTH + BIG):
    letter = findLetter(i-1)
    P1 += letter
print(P1)

