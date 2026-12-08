import sys
import math
from collections import deque
from z3 import *

def findIter(v, lseed):
    if (v < lseed):
        return -1
    s = Solver()
    si = Int("I")
    s.add((si)*(si+1)<=2*(v-lseed))

    #print(s.check())
    s.add(2*(v-lseed)<(si+1)*(si+2))
    #print(s.check())
    s.check()
    m = s.model()
    #print(m)
    return m[si].as_long()

a = []
for i in range(68):
    a.append(findIter(i,5))
print(a)

SEED = "abcde"
LSEED = len(SEED)
def findLetter(v):
    if (v < LSEED):
        return SEED[v]
    iter = findIter(v, LSEED)
    low = iter * (iter + 1) // 2
    high = (iter +1) * (iter+2) // 2
    print([low, high, high - low])
    return iter

a = []
for i in range(68):
    a.append(findLetter(i))
print(a)
assert False

def kernelSize(length, offset):
    s = Solver()
    sx = Real("X")
    #print(length)
    #print(lseed)
    s.add((sx*(sx+1)/2)+offset==length)
    #print(S.check())
    s.add(sx > 0)
    print(s.check())
    M = s.model()
    sv = M[sx]
    sv2 = sv.approx(2)
    sv2n = sv2.numerator_as_long()
    sv2d = sv2.denominator_as_long()
    return math.ceil(sv2n/sv2d)

def kernel(seed, start, length):
    lseed = len(seed)
    end = start + length
    ks = kernelSize(end, lseed)
    print(ks)
    kernel = seed
    iteration = 0
    while len(kernel) <= lseed + 2*ks:
        sub = kernel[iteration:iteration+iteration+1]
        kernel = kernel + "".join(reversed(sub))
        iteration += 1
    return kernel

input = sys.stdin.read().strip()
lines = input.splitlines()
OSEED = lines[0].split(" ")[-1]
START = int(lines[1].split(" ")[-1])
LENGTH = int(lines[2].split(" ")[-1])

print([OSEED, START, LENGTH])

seed = OSEED

iteration = 1
while len(seed) < START+LENGTH:
    sub = seed[iteration-1:iteration+iteration-1]
    seed = seed + "".join(reversed(sub))
    iteration += 1
    #print(seed)

print(seed)
print(seed[START-1:START+LENGTH-1])
k = kernel(OSEED, START, LENGTH)
print(len(k))

assert False
BIG = 100000000000000

print(BIG+START)

BEND=BIG+START+LENGTH

i = 1
n = 0
#while n < BEND:
#    n += i
#    i += 1

# 14142137
print([i, n, math.isqrt(i)])
