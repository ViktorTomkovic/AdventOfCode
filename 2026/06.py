import sys
import math
from collections import deque

input = sys.stdin.read().strip()
graph = ["graph G {", "  layout=dot", "  splines=ortho", "  node [shape=circle]"]

V = set()
E = []
A = {}
for line in input.splitlines():
    parent = line[:line.find("-")]
    children = line[line.find("-")+1:].split(",")
    #print(parent)
    #print(children)
    if parent not in V:
        V.add(parent)
        A[parent] = []

    for child in children:
        graph.append("--".join([parent, child]))
        if child not in V:
            V.add(child)
            A[child] = [ parent ]
        else:
            A[child].append(parent)
        E.append((parent, child))
        E.append((child, parent))
        A[parent].append(child)
        

graph.append("}")
#print(V)
#print(E)
#print(A)

C = [k for k, v in A.items() if len(v) == 2]
#print(C)

def distanceFrom(v, A):
    visited = {}
    un = deque()
    un.append((0,v))
    while un:
        dist,cur = un.popleft()
        if cur in visited:
            continue
        visited[cur] = dist
        for neigh in A[cur]:
            un.append((dist+1, neigh))
    return visited

DF1 = distanceFrom(C[0], A)
#print(DF1)

DF = []
for c in C:
    DF.append(distanceFrom(c, A))

#print(DF)

#for df in DF:
#    for c in C:
#        print([c, df[c]])
sides = sorted([DF1[c] for c in C])[1:-1]
wantedDistance = sides[0] // 2 + sides[1] // 2
W = set()
WW = ''
for a in A.keys():
    equi = True
    for df in DF:
        if df[a] != wantedDistance:
            equi = False
    if equi:
        W.add(a)
        WW = a
print([W, WW])

UV = {}

for a in A:
    UV[a] = [sides[0]-(DF[0][a] + DF[1][a] - sides[1])/2, sides[1]-(DF[0][a] + DF[2][a] - sides[0]) / 2]

print(UV[WW])
V2026=UV['2026']
print(V2026)
VA = UV['1']
VB = UV['2']
VC = UV['3']
TA = [47, 30]
TB = [29, 59]
TC = [56, 35]
def tran(a, t):
    return [a[0] + t[0], a[1] + t[1]]
def diff(a, b):
    return [b[0]-a[0], b[1]-a[1]]
def lll(a, b):
    dd = diff(a,b)
    return math.sqrt(dd[0] * dd[0] + dd[1] * dd[1])
def incenter(a,b,c):
    la = lll(b, c)
    lb = lll(a, c)
    lc = lll(a, b)
    return [(la*a[0] + lb*b[0] + lc*c[0]) / (la+lb+lc), (la*a[1] + lb*b[1] + lc*c[1]) / (la+lb+lc)]
LA = lll(VB, VC)
LB = lll(VA, VC)
LC = lll(VA, VB)
IABC = incenter(VA, VB, VC)
TIABC = incenter(TA, TB, TC)
c123 = [IABC, UV['1'], UV['2'], UV['3']]
t123 = [TIABC, TA, TB, TC]
print(c123)
print(t123)
print([diff(VA, IABC), diff(VB, IABC), diff(VC, IABC)])
print([diff(TA, TIABC), diff(TB, TIABC), diff(TC, TIABC)])
translateVector=diff(IABC, TIABC)
T2026=tran(V2026, translateVector)
print(T2026)
#for v in ['1','2','3', '2026']:
#    wt = []
#    for df in DF:
#        wt.append(df[v])
#    print(wt)
