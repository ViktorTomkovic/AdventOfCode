import sys
import math
from enum import Enum
from collections import deque;

input = sys.stdin.read().strip()

POS = {}

class RT(Enum):
    FROM = 1
    BETWEEN = 2
    END = 3

def resolve(rule):
    rt, *a = rule
    match rt:
        case RT.FROM:
            (tx, ty) = a[3]
            (fx, fy) = POS[a[2]]
            POS[a[0]] = (fx + tx, fy + ty)
        case RT.BETWEEN:
            (ax, ay) = POS[a[1]]
            (bx, by) = POS[a[2]]
            POS[a[0]] = ((ax + bx) / 2, (ay + by) / 2)
        case RT.END:
            (ax, ay) = POS[a[1]]
            (bx, by) = POS[a[2]]
            (tx, ty) = (bx-ax, by-ay)
            POS[a[0]] = ((ax + 2*tx), (ay + 2*ty))
R=[]
#print(len(input.splitlines()))
for line in input.splitlines():
    p = line.split(" ")
    if "is at" in line:
        x,y = p[3].split(",")
        x,y = int(x), int(y)
        POS[p[0]] = (x,y)
    elif "from" in line:
        x,y = p[2].split(",")
        x,y = int(x), int(y)
        R.append([RT.FROM, p[0], p[4], p[4], (x,y)])
        R.append([RT.FROM, p[4], p[0], p[0], (-x,-y)])
    elif "is between" in line:
        R.append([RT.BETWEEN, p[0], p[3], p[5]])
        R.append([RT.END, p[5], p[3], p[0]])
        R.append([RT.END, p[3], p[5], p[0]])

[print(r) for r in R if r[1] == 'X']

solved = True

while solved:
    solved = False
    for r in R:
        #print(r)
        if r[1] not in POS and r[2] in POS and r[3] in POS:
            resolve(r)
            solved = True
    #print(len(POS))
    print(solved)

print(len(POS))
print(len(set([r[1] for r in R])))
print(["SHOVEL", POS["SHOVEL"]])
#print(["X", POS["X"]])

Q = deque(["X"])
V = set()

while Q:
    p = Q.popleft()
    if p in V:
        continue
    V.add(p)
    for r in R:
        if p == r[1]:
            Q.append(r[2])
            Q.append(r[3])

print(V)
VV = V - POS.keys()
print([len(V), len(POS.keys()), len(VV)])
