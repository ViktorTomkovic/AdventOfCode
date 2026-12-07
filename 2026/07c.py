import sys
import math
from enum import Enum
from collections import deque;
from z3 import *

S = Solver()

vx = lambda label: Real(f"{label}_x")
vy = lambda label: Real(f"{label}_y")

input = sys.stdin.read().strip()

#print(len(input.splitlines()))
for line in input.splitlines():
    p = line.split(" ")
    if "is at" in line:
        x,y = p[3].split(",")
        x,y = int(x), int(y)
        label = p[0]
        #print([label, (x, y)])
        S.add(vx(label) == x)
        S.add(vy(label) == y)
    elif "from" in line:
        x,y = p[2].split(",")
        x,y = int(x), int(y)
        label = p[0]
        lfrom = p[4]
        #print([label, (x, y), lfrom])
        S.add(vx(lfrom) + x == vx(label))
        S.add(vy(lfrom) + y == vy(label))
    elif "is between" in line:
        label = p[0]
        la = p[3]
        lb = p[5]
        #print([label, la, lb])
        S.add((vx(la) + vx(lb)) == 2*vx(label))
        S.add((vy(la) + vy(lb)) == 2*vy(label))
    else:
        assert False
    print(S.check())
    #if S.check() == unsat:
    #    S.pop()
    #    print(f"BAD {line}")
    #else:
    #    pass

print(S.check())
M = S.model()

sx = M[vx("SHOVEL")]
sy = M[vy("SHOVEL")]
xx = M[vx("X")]
xy = M[vy("X")]

print((sx, sy))
print((xx, xy))

